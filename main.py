#!/usr/bin/env python3
"""
Wordle AI 游戏机器人 - 主程序
支持每日单词、随机单词和指定单词三种游戏模式
"""

import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

from game.game_manager import GameManager

def main():
    print("🤖 Wordle AI 游戏机器人启动！")
    print("=" * 50)
    
    manager = GameManager()
    
    while True:
        print("\n请选择游戏模式:")
        print("1. 每日单词挑战")
        print("2. 随机单词挑战") 
        print("3. 指定单词挑战")
        print("4. 退出")
        
        choice = input("\n请输入选择 (1-4): ").strip()
        
        if choice == '1':
            print("\n🎯 开始每日单词挑战...")
            try:
                session = manager.play_daily_game()
                print(f"\n📈 游戏统计: {'获胜' if session.is_won else '失败'}, 用时 {len(session.attempts)} 轮")
            except Exception as e:
                print(f"❌ 游戏出错: {e}")
                
        elif choice == '2':
            print("\n🎲 开始随机单词挑战...")
            try:
                session = manager.play_random_game()
                print(f"\n📈 游戏统计: {'获胜' if session.is_won else '失败'}, 用时 {len(session.attempts)} 轮")
            except Exception as e:
                print(f"❌ 游戏出错: {e}")
                
        elif choice == '3':
            target = input("\n请输入目标单词 (5个字母): ").strip().upper()
            if len(target) == 5 and target.isalpha():
                print(f"\n🎯 开始挑战单词: {target}")
                try:
                    session = manager.play_word_game(target)
                    print(f"\n📈 游戏统计: {'获胜' if session.is_won else '失败'}, 用时 {len(session.attempts)} 轮")
                except Exception as e:
                    print(f"❌ 游戏出错: {e}")
            else:
                print("❌ 请输入有效的5字母单词")
                
        elif choice == '4':
            print("\n👋 感谢使用 Wordle AI 游戏机器人！")
            break
            
        else:
            print("❌ 无效选择，请重新输入")

if __name__ == "__main__":
    main()
