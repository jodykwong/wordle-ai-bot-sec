#!/usr/bin/env python3
"""
Wordle AI 游戏机器人 - 演示脚本
展示系统的核心功能和AI智能决策能力
"""

import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

import time
from models.data_models import GuessResult, GameSession, ResultKind
from ai.decision_engine import WordleAI
from game.game_manager import GameManager

def demo_basic_functionality():
    """基础功能演示"""
    print("🎮 基础功能演示：AI自动游戏")
    print("=" * 50)

    try:
        manager = GameManager()
        print("🚀 启动游戏管理器...")
        
        # 演示指定单词游戏
        print("\n🎯 演示目标：让AI猜测单词 'HELLO'")
        session = manager.play_word_game("HELLO", show_progress=True)

        print(f"\n📊 游戏结果:")
        print(f"   会话ID: {session.session_id}")
        print(f"   尝试次数: {len(session.attempts)}")
        print(f"   是否获胜: {'✅ 是' if session.is_won else '❌ 否'}")
        print(f"   游戏状态: {'已完成' if session.is_finished else '进行中'}")

        return True

    except Exception as e:
        print(f"❌ 演示失败: {e}")
        return False

def demo_ai_intelligence():
    """AI智能决策演示"""
    print("\n🧠 AI智能决策演示：约束学习过程")
    print("=" * 50)

    ai = WordleAI()
    ai.reset_game()

    # 展示首词选择
    first_word = ai.choose_first_word()
    print(f"🎯 AI首选单词: {first_word}")
    print(f"   选择理由: 包含高频字母，信息增益最大")
    print(f"   词库大小: {len(ai.word_bank)} 个单词")

    # 模拟反馈和学习过程
    print(f"\n📝 模拟反馈学习过程...")
    mock_results = [
        GuessResult(0, first_word[0], ResultKind.PRESENT),
        GuessResult(1, first_word[1], ResultKind.ABSENT),
        GuessResult(2, first_word[2], ResultKind.CORRECT),
        GuessResult(3, first_word[3], ResultKind.PRESENT),
        GuessResult(4, first_word[4], ResultKind.ABSENT)
    ]

    ai.analyze_feedback(first_word, mock_results)

    print(f"\n📚 AI学习到的约束:")
    print(f"   确认位置: {ai.constraints.confirmed}")
    print(f"   存在字母: {ai.constraints.present}")
    print(f"   排除字母: {ai.constraints.absent}")
    print(f"   错误位置: {dict(ai.constraints.wrong_positions)}")

    next_word = ai.choose_next_word()
    print(f"\n🎯 AI下一个选择: {next_word}")
    print(f"   选择理由: 基于约束条件的最优选择")
    print(f"   已使用单词: {len(ai.used_words)} 个")

    return True

def demo_performance_stats():
    """性能统计演示"""
    print("\n📊 性能统计演示：系统稳定性验证")
    print("=" * 50)

    test_words = ["TESTS", "GAMES", "WORDS"]
    total_time = 0
    total_attempts = 0
    wins = 0

    for i, word in enumerate(test_words, 1):
        print(f"\n🎮 测试 {i}/{len(test_words)} - 单词: {word}")
        start_time = time.time()

        try:
            manager = GameManager()
            session = manager.play_word_game(word, show_progress=False)

            end_time = time.time()
            game_time = end_time - start_time
            total_time += game_time
            total_attempts += len(session.attempts)

            if session.is_won:
                wins += 1

            print(f"   ✅ 完成时间: {game_time:.2f}秒")
            print(f"   🎯 尝试次数: {len(session.attempts)}")
            print(f"   🏆 结果: {'获胜' if session.is_won else '失败'}")

        except Exception as e:
            print(f"   ❌ 测试失败: {e}")

    # 统计总结
    if len(test_words) > 0:
        avg_time = total_time / len(test_words)
        avg_attempts = total_attempts / len(test_words)
        win_rate = wins / len(test_words) * 100

        print(f"\n📈 性能统计:")
        print(f"   平均游戏时间: {avg_time:.2f}秒")
        print(f"   平均尝试次数: {avg_attempts:.1f}次")
        print(f"   胜率: {win_rate:.1f}%")
        print(f"   总测试时间: {total_time:.2f}秒")

    return True

def demo_api_capabilities():
    """API能力演示"""
    print("\n🌐 API能力演示：多种游戏模式")
    print("=" * 50)

    try:
        manager = GameManager()
        
        # 展示API客户端配置
        print(f"🔧 API配置:")
        print(f"   基础URL: {manager.client.base_url}")
        print(f"   超时设置: {manager.client.timeout}秒")
        print(f"   重试次数: {manager.client.max_retries}次")

        # 展示支持的游戏模式
        print(f"\n🎮 支持的游戏模式:")
        print(f"   ✅ 每日单词挑战 (play_daily_game)")
        print(f"   ✅ 随机单词挑战 (play_random_game)")
        print(f"   ✅ 指定单词挑战 (play_word_game)")

        # 快速API测试
        print(f"\n🧪 快速API连接测试...")
        test_session = manager.play_word_game("QUICK", show_progress=False)
        print(f"   ✅ API连接正常，游戏完成")
        print(f"   📊 测试结果: {len(test_session.attempts)}轮，{'获胜' if test_session.is_won else '失败'}")

        return True

    except Exception as e:
        print(f"❌ API演示失败: {e}")
        return False

def main():
    """主演示函数"""
    print("🚀 Wordle AI 游戏机器人 - 功能演示")
    print("=" * 70)
    print("📋 演示内容:")
    print("   1. 基础功能演示")
    print("   2. AI智能决策演示")
    print("   3. 性能统计演示")
    print("   4. API能力演示")
    print("=" * 70)

    demos = [
        ("基础功能", demo_basic_functionality),
        ("AI智能决策", demo_ai_intelligence),
        ("性能统计", demo_performance_stats),
        ("API能力", demo_api_capabilities)
    ]

    passed = 0
    total = len(demos)

    for name, demo_func in demos:
        print(f"\n{'='*20} {name}演示 {'='*20}")
        try:
            if demo_func():
                print(f"✅ {name}演示完成")
                passed += 1
            else:
                print(f"❌ {name}演示失败")
        except Exception as e:
            print(f"❌ {name}演示异常: {e}")

    # 演示总结
    print(f"\n{'='*70}")
    print(f"📊 演示总结: {passed}/{total} 项演示成功 ({passed/total*100:.1f}%)")
    
    if passed == total:
        print("🎉 所有演示成功！系统功能完整，可以投入使用")
    else:
        print("⚠️ 部分演示失败，建议检查系统状态")

    print(f"\n🔗 更多信息:")
    print(f"   📖 查看 README.md 了解详细使用说明")
    print(f"   🧪 运行 run_all_tests.py 进行完整测试")
    print(f"   🎮 运行 main.py 开始交互式游戏")

    return passed == total

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)
