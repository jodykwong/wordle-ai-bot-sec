import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

def validate_all_modules():
    try:
        from models.data_models import GuessResult, GameSession
        from ai.decision_engine import WordleAI
        from game.game_manager import GameManager

        # 基础功能测试
        ai = WordleAI()
        word = ai.choose_first_word()
        session = GameSession()

        print("✅ 所有模块导入成功")
        print(f"✅ AI首词: {word}")
        print(f"✅ 会话ID: {session.session_id}")
        print(f"✅ 词库大小: {len(ai.word_bank)}")
        return True
    except Exception as e:
        print(f"❌ 验证失败: {e}")
        return False

if __name__ == "__main__":
    validate_all_modules()
