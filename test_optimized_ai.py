import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))
from game.game_manager import GameManager

print('🧪 测试优化后的AI算法...')
manager = GameManager()

# 测试不同类型的单词
test_words = [
    'PLANT',  # 常见词汇，无重复字母
    'STORM',  # 辅音较多
    'OCEAN',  # 元音较多
    'LIGHT',  # 包含GH组合
    'MUSIC',  # 平衡的字母组合
    'DREAM',  # 常见词汇
    'FRESH',  # 包含SH组合
    'BRAVE'   # 无重复字母，平衡组合
]
total_attempts = 0
wins = 0

for word in test_words:
    print(f'\n🎯 测试单词: {word}')
    try:
        session = manager.play_word_game(word, show_progress=True)
        attempts = len(session.attempts)
        won = session.is_won
        
        total_attempts += attempts
        if won:
            wins += 1
            
        print(f'   结果: {"获胜" if won else "失败"} - {attempts}轮')
        
    except Exception as e:
        print(f'   错误: {e}')

print(f'\n📊 总体统计:')
print(f'   胜率: {wins}/{len(test_words)} ({wins/len(test_words)*100:.1f}%)')
print(f'   平均轮数: {total_attempts/len(test_words):.1f}')
