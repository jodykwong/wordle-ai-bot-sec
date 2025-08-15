import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))
from game.game_manager import GameManager

print('🧪 测试更难的单词: QUEEN')
manager = GameManager()

# 测试指定单词模式 - 使用QUEEN作为目标
try:
    session = manager.play_word_game('QUEEN', show_progress=True)
    print(f'✅ 测试结果: {"获胜" if session.is_won else "失败"}, 用时 {len(session.attempts)} 轮')
except Exception as e:
    print(f'❌ 测试失败: {e}')
