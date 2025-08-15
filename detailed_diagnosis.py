#!/usr/bin/env python3
"""
详细诊断脚本 - 捕获具体的失败信息
"""

import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

import time
import traceback
from models.data_models import GuessResult, GameSession, ResultKind
from ai.decision_engine import WordleAI
from client.api_client import WordleAPIClient, WordleAPIError
from game.game_manager import GameManager

def detailed_check_imports():
    """详细检查模块导入"""
    print("🔍 详细检查模块导入...")
    try:
        from models.data_models import GuessResult, GameSession, ResultKind
        print("   ✅ models.data_models 导入成功")
        
        from ai.decision_engine import WordleAI
        print("   ✅ ai.decision_engine 导入成功")
        
        from client.api_client import WordleAPIClient, WordleAPIError
        print("   ✅ client.api_client 导入成功")
        
        from game.game_manager import GameManager
        print("   ✅ game.game_manager 导入成功")
        
        from core.config import config
        print("   ✅ core.config 导入成功")
        
        return True
    except ImportError as e:
        print(f"   ❌ 导入错误: {e}")
        traceback.print_exc()
        return False

def detailed_check_api_connection():
    """详细检查API连接"""
    print("🔍 详细检查API连接...")
    try:
        client = WordleAPIClient()
        print(f"   📡 API基础URL: {client.base_url}")
        print(f"   ⏱️ 超时设置: {client.timeout}秒")
        print(f"   🔄 重试次数: {client.max_retries}")
        
        # 测试简单的API调用
        print("   🧪 测试API调用...")
        start_time = time.time()
        results = client.guess_word("TESTS", "HELLO")
        end_time = time.time()
        
        response_time = end_time - start_time
        print(f"   ⚡ 响应时间: {response_time:.2f}秒")
        print(f"   📊 返回结果数量: {len(results)}")
        
        if len(results) == 5:
            print("   ✅ API连接正常")
            return True
        else:
            print(f"   ❌ API返回结果数量错误: {len(results)} != 5")
            return False
            
    except Exception as e:
        print(f"   ❌ API连接错误: {e}")
        traceback.print_exc()
        return False

def detailed_check_ai_functionality():
    """详细检查AI功能"""
    print("🔍 详细检查AI功能...")
    try:
        ai = WordleAI()
        print(f"   📚 词库大小: {len(ai.word_bank)}")
        
        ai.reset_game()
        print("   🔄 AI状态重置成功")
        
        # 检查首词选择
        word = ai.choose_first_word()
        print(f"   🎯 首词选择: {word}")
        print(f"   📏 首词长度: {len(word)}")
        print(f"   🔤 是否为字母: {word.isalpha()}")
        print(f"   📝 是否大写: {word.isupper()}")
        print(f"   🔢 尝试次数: {ai.attempt_count}")
        
        if len(word) != 5 or not word.isalpha() or not word.isupper():
            print("   ❌ 首词选择不符合要求")
            return False
            
        # 检查约束学习
        print("   🧠 测试约束学习...")
        results = [GuessResult(i, 'A', ResultKind.ABSENT) for i in range(5)]
        ai.analyze_feedback("AAAAA", results)
        print(f"   📋 约束条件更新: absent={ai.constraints.absent}")
        
        # 检查下一词选择
        next_word = ai.choose_next_word()
        print(f"   🎯 下一词选择: {next_word}")
        print(f"   🔄 是否与首词不同: {next_word != word}")
        
        if len(next_word) == 5 and next_word != word:
            print("   ✅ AI功能正常")
            return True
        else:
            print("   ❌ AI功能异常")
            return False
            
    except Exception as e:
        print(f"   ❌ AI功能错误: {e}")
        traceback.print_exc()
        return False

def detailed_check_game_flow():
    """详细检查游戏流程"""
    print("🔍 详细检查游戏流程...")
    try:
        manager = GameManager()
        print("   🎮 游戏管理器创建成功")
        
        print("   🧪 开始测试游戏...")
        start_time = time.time()
        session = manager.play_word_game("QUICK", show_progress=False)
        end_time = time.time()
        
        game_time = end_time - start_time
        print(f"   ⏱️ 游戏时间: {game_time:.2f}秒")
        print(f"   🆔 会话ID: {session.session_id}")
        print(f"   🎯 尝试次数: {len(session.attempts)}")
        print(f"   🏁 游戏结束: {session.is_finished}")
        print(f"   🏆 游戏结果: {'获胜' if session.is_won else '失败'}")
        
        if (session.session_id != "" and 
            len(session.attempts) > 0 and 
            len(session.attempts) <= 6 and
            session.is_finished):
            print("   ✅ 游戏流程正常")
            return True
        else:
            print("   ❌ 游戏流程异常")
            return False
                
    except Exception as e:
        print(f"   ❌ 游戏流程错误: {e}")
        traceback.print_exc()
        return False

def detailed_check_performance():
    """详细检查性能指标"""
    print("🔍 详细检查性能指标...")
    try:
        print("   ⚡ 开始性能测试...")
        start_time = time.time()
        
        manager = GameManager()
        session = manager.play_word_game("SPEED", show_progress=False)
        
        end_time = time.time()
        game_time = end_time - start_time
        
        print(f"   ⏱️ 游戏时间: {game_time:.2f}秒")
        print(f"   📊 性能要求: <10秒")
        
        if game_time < 10.0:
            print("   ✅ 性能指标达标")
            return True
        else:
            print(f"   ❌ 性能指标不达标: {game_time:.2f}秒 > 10秒")
            return False
        
    except Exception as e:
        print(f"   ❌ 性能检查错误: {e}")
        traceback.print_exc()
        return False

def detailed_check_files():
    """详细检查文件完整性"""
    print("🔍 详细检查文件完整性...")
    
    required_files = [
        'README.md',
        'demo.py',
        'main.py',
        'run_all_tests.py',
        'src/models/data_models.py',
        'src/ai/decision_engine.py',
        'src/client/api_client.py',
        'src/game/game_manager.py',
        'src/core/config.py',
        'tests/test_suite.py',
        'tests/integration_tests.py'
    ]
    
    missing_files = []
    for file in required_files:
        if os.path.exists(file):
            print(f"   ✅ {file}")
        else:
            print(f"   ❌ {file} - 缺失")
            missing_files.append(file)
    
    if not missing_files:
        print("   ✅ 所有必需文件存在")
        return True
    else:
        print(f"   ❌ 缺失文件: {missing_files}")
        return False

def main():
    """主诊断函数"""
    print("🚀 详细系统诊断开始")
    print("=" * 70)
    
    checks = [
        ("模块导入", detailed_check_imports),
        ("API连接", detailed_check_api_connection),
        ("AI功能", detailed_check_ai_functionality),
        ("游戏流程", detailed_check_game_flow),
        ("性能指标", detailed_check_performance),
        ("文件完整性", detailed_check_files)
    ]
    
    passed = 0
    total = len(checks)
    
    for name, check_func in checks:
        print(f"\n{'='*20} {name}检查 {'='*20}")
        try:
            if check_func():
                print(f"✅ {name}: 通过")
                passed += 1
            else:
                print(f"❌ {name}: 失败")
        except Exception as e:
            print(f"❌ {name}: 异常 - {e}")
            traceback.print_exc()
    
    print(f"\n{'='*70}")
    print(f"📊 详细诊断结果: {passed}/{total} ({passed/total*100:.1f}%)")
    
    if passed == total:
        print("🎉 所有检查通过！")
    else:
        print("⚠️ 存在问题，需要修复")
    
    return passed == total

if __name__ == "__main__":
    main()
