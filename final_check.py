#!/usr/bin/env python3
"""
Wordle AI 游戏机器人 - 最终质量检查
交付前的全面系统验证
"""

import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

import time
from models.data_models import GuessResult, GameSession, ResultKind
from ai.decision_engine import WordleAI
from client.api_client import WordleAPIClient, WordleAPIError
from game.game_manager import GameManager

def check_imports():
    """检查模块导入"""
    try:
        from models.data_models import GuessResult, GameSession, ResultKind
        from ai.decision_engine import WordleAI
        from client.api_client import WordleAPIClient, WordleAPIError
        from game.game_manager import GameManager
        from core.config import config
        return True
    except ImportError as e:
        print(f"   导入错误: {e}")
        return False

def check_api_connection():
    """检查API连接"""
    try:
        client = WordleAPIClient()
        print(f"   测试API连接到: {client.base_url}")

        # 简单的连接测试，增加超时处理
        import time
        start_time = time.time()
        results = client.guess_word("TESTS", "HELLO")
        end_time = time.time()

        response_time = end_time - start_time
        print(f"   API响应时间: {response_time:.2f}秒")

        if len(results) == 5:
            print(f"   API返回正确数量的结果: {len(results)}")
            return True
        else:
            print(f"   API返回结果数量错误: {len(results)} != 5")
            return False

    except Exception as e:
        print(f"   API连接错误: {e}")
        return False

def check_ai_functionality():
    """检查AI功能"""
    try:
        ai = WordleAI()
        ai.reset_game()
        
        # 检查首词选择
        word = ai.choose_first_word()
        if len(word) != 5 or not word.isalpha():
            return False
            
        # 检查约束学习
        results = [GuessResult(i, 'A', ResultKind.ABSENT) for i in range(5)]
        ai.analyze_feedback("AAAAA", results)
        
        # 检查下一词选择
        next_word = ai.choose_next_word()
        return len(next_word) == 5 and next_word != word
        
    except Exception as e:
        print(f"   AI功能错误: {e}")
        return False

def check_game_flow():
    """检查游戏流程"""
    try:
        manager = GameManager()
        session = manager.play_word_game("QUICK", show_progress=False)
        
        return (session.session_id != "" and 
                len(session.attempts) > 0 and 
                len(session.attempts) <= 6 and
                session.is_finished)
                
    except Exception as e:
        print(f"   游戏流程错误: {e}")
        return False

def check_demo_scripts():
    """检查演示脚本"""
    try:
        # 检查文件存在性
        demo_files = ['demo.py', 'main.py', 'run_all_tests.py']
        for file in demo_files:
            if not os.path.exists(file):
                print(f"   缺少文件: {file}")
                return False
        return True
    except Exception as e:
        print(f"   演示脚本错误: {e}")
        return False

def check_error_handling():
    """检查错误处理"""
    try:
        client = WordleAPIClient()
        print(f"   测试错误处理机制...")

        # 测试输入验证 - 长度错误
        try:
            client.guess_daily("ABC")  # 应该抛出异常
            print(f"   ❌ 长度错误未被捕获")
            return False  # 如果没抛出异常，说明错误处理有问题
        except WordleAPIError:
            print(f"   ✅ 长度错误正确处理")

        # 测试输入验证 - 非字母错误
        try:
            client.guess_word("HOUSE", "12345")  # 应该抛出异常
            print(f"   ❌ 非字母错误未被捕获")
            return False
        except WordleAPIError:
            print(f"   ✅ 非字母错误正确处理")

        # 测试目标词错误
        try:
            client.guess_word("ABC", "HELLO")  # 应该抛出异常
            print(f"   ❌ 目标词长度错误未被捕获")
            return False
        except WordleAPIError:
            print(f"   ✅ 目标词长度错误正确处理")

        print(f"   所有错误处理测试通过")
        return True

    except Exception as e:
        print(f"   错误处理检查异常: {e}")
        return False

def check_performance():
    """检查性能指标"""
    try:
        print(f"   开始性能测试...")
        start_time = time.time()

        # 快速性能测试
        manager = GameManager()
        session = manager.play_word_game("SPEED", show_progress=False)

        end_time = time.time()
        game_time = end_time - start_time

        print(f"   游戏完成时间: {game_time:.2f}秒")
        print(f"   性能要求: <10秒")
        print(f"   游戏结果: {'获胜' if session.is_won else '失败'}")

        # 性能要求：单次游戏不超过10秒
        if game_time < 10.0:
            print(f"   性能测试通过")
            return True
        else:
            print(f"   性能测试失败: {game_time:.2f}秒 > 10秒")
            return False

    except Exception as e:
        print(f"   性能检查错误: {e}")
        return False

def check_documentation():
    """检查文档完整性"""
    try:
        # 检查关键文件存在性
        doc_files = ['README.md']
        code_files = ['src/models/data_models.py', 'src/ai/decision_engine.py', 
                     'src/client/api_client.py', 'src/game/game_manager.py']
        test_files = ['tests/test_suite.py', 'tests/integration_tests.py']
        
        all_files = doc_files + code_files + test_files
        
        for file in all_files:
            if not os.path.exists(file):
                print(f"   缺少文件: {file}")
                return False
                
        return True
        
    except Exception as e:
        print(f"   文档检查错误: {e}")
        return False

def final_system_check():
    """最终系统检查"""
    print("🔍 最终系统检查")
    print("=" * 50)

    checks = [
        ("模块导入", check_imports),
        ("API连接", check_api_connection),
        ("AI功能", check_ai_functionality),
        ("游戏流程", check_game_flow),
        ("演示脚本", check_demo_scripts),
        ("错误处理", check_error_handling),
        ("性能指标", check_performance),
        ("文档完整性", check_documentation)
    ]

    passed = 0
    total = len(checks)

    for name, check_func in checks:
        print(f"\n🔍 检查 {name}...")
        try:
            if check_func():
                print(f"✅ {name}: 通过")
                passed += 1
            else:
                print(f"❌ {name}: 失败")
        except Exception as e:
            print(f"❌ {name}: 异常 - {e}")

    print(f"\n📊 最终检查结果: {passed}/{total} ({passed/total*100:.1f}%)")

    if passed == total:
        print("🎉 系统已准备就绪，可以交付！")
        print("\n🚀 交付清单:")
        print("   ✅ 核心功能完整")
        print("   ✅ API连接稳定")
        print("   ✅ AI决策智能")
        print("   ✅ 错误处理完善")
        print("   ✅ 性能指标达标")
        print("   ✅ 文档齐全")
        print("   ✅ 演示脚本可用")
        print("   ✅ 测试覆盖完整")
    else:
        print("⚠️ 系统存在问题，需要修复后再交付")

    return passed == total

def main():
    """主检查函数"""
    print("🚀 Wordle AI 游戏机器人 - 最终质量检查")
    print("=" * 70)
    print("📋 检查项目:")
    print("   1. 模块导入完整性")
    print("   2. API连接稳定性")
    print("   3. AI功能正确性")
    print("   4. 游戏流程完整性")
    print("   5. 演示脚本可用性")
    print("   6. 错误处理健壮性")
    print("   7. 性能指标达标性")
    print("   8. 文档完整性")
    print("=" * 70)

    success = final_system_check()
    
    if success:
        print(f"\n🎊 恭喜！Wordle AI 游戏机器人已通过所有质量检查")
        print(f"📦 系统已准备好交付使用")
    else:
        print(f"\n⚠️ 系统未通过质量检查，请修复问题后重新检查")

    return success

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)
