import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

from typing import List
from models.data_models import GameSession
from client.api_client import WordleAPIClient, WordleAPIError
from ai.decision_engine import WordleAI

class GameManager:
    def __init__(self):
        self.client = WordleAPIClient()
        self.ai = WordleAI()

    def play_daily_game(self, show_progress: bool = True) -> GameSession:
        """玩每日Wordle游戏"""
        session = GameSession()
        self.ai.reset_game()

        if show_progress:
            print("🎮 开始每日Wordle游戏...")

        for attempt in range(1, 7):
            if show_progress:
                print(f"\n--- 第 {attempt} 轮 ---")

            # 选择猜测单词
            guess = self.ai.choose_first_word() if attempt == 1 else self.ai.choose_next_word()
            if show_progress:
                print(f"🤖 AI选择: {guess}")

            try:
                # 调用API进行猜测
                results = self.client.guess_daily(guess)
                session.add_attempt(results)

                # 显示结果
                if show_progress:
                    result_display = ''.join(str(r.result) for r in results)
                    print(f"📊 结果: {guess} {result_display}")

                # 检查游戏是否结束
                if session.is_won:
                    if show_progress:
                        print(f"🎉 第 {attempt} 轮获胜！")
                    break

                # 分析反馈，为下一轮做准备
                self.ai.analyze_feedback(guess, results)

            except WordleAPIError as e:
                if show_progress:
                    print(f"❌ API错误: {e}")
                break

        if show_progress:
            session.display_results()

        return session

    def play_word_game(self, target_word: str, show_progress: bool = True) -> GameSession:
        """玩指定单词的Wordle游戏"""
        session = GameSession(target_word=target_word.upper())
        self.ai.reset_game()

        if show_progress:
            print(f"🎮 开始Wordle游戏，目标单词: {target_word.upper()}")

        for attempt in range(1, 7):
            if show_progress:
                print(f"\n--- 第 {attempt} 轮 ---")

            # 选择猜测单词
            guess = self.ai.choose_first_word() if attempt == 1 else self.ai.choose_next_word()
            if show_progress:
                print(f"🤖 AI选择: {guess}")

            try:
                # 调用API进行猜测
                results = self.client.guess_word(target_word, guess)
                session.add_attempt(results)

                # 显示结果
                if show_progress:
                    result_display = ''.join(str(r.result) for r in results)
                    print(f"📊 结果: {guess} {result_display}")

                # 检查游戏是否结束
                if session.is_won:
                    if show_progress:
                        print(f"🎉 第 {attempt} 轮获胜！")
                    break

                # 分析反馈，为下一轮做准备
                self.ai.analyze_feedback(guess, results)

            except WordleAPIError as e:
                if show_progress:
                    print(f"❌ API错误: {e}")
                break

        if show_progress:
            session.display_results()

        return session

    def play_random_game(self, show_progress: bool = True) -> GameSession:
        """玩随机Wordle游戏"""
        session = GameSession()
        self.ai.reset_game()

        if show_progress:
            print("🎮 开始随机Wordle游戏...")

        for attempt in range(1, 7):
            if show_progress:
                print(f"\n--- 第 {attempt} 轮 ---")

            # 选择猜测单词
            guess = self.ai.choose_first_word() if attempt == 1 else self.ai.choose_next_word()
            if show_progress:
                print(f"🤖 AI选择: {guess}")

            try:
                # 调用API进行猜测
                results = self.client.guess_random(guess)
                session.add_attempt(results)

                # 显示结果
                if show_progress:
                    result_display = ''.join(str(r.result) for r in results)
                    print(f"📊 结果: {guess} {result_display}")

                # 检查游戏是否结束
                if session.is_won:
                    if show_progress:
                        print(f"🎉 第 {attempt} 轮获胜！")
                    break

                # 分析反馈，为下一轮做准备
                self.ai.analyze_feedback(guess, results)

            except WordleAPIError as e:
                if show_progress:
                    print(f"❌ API错误: {e}")
                break

        if show_progress:
            session.display_results()

        return session

# 自测试
if __name__ == "__main__":
    manager = GameManager()
    print("✅ 游戏管理器测试通过")
