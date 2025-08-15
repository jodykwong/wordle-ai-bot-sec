import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))

import time
from models.data_models import GuessResult, GameSession, ResultKind
from ai.decision_engine import WordleAI
from client.api_client import WordleAPIClient, WordleAPIError
from game.game_manager import GameManager

class BaseTest:
    """测试基类，使用标准库assert而不是pytest"""
    def __init__(self, test_name):
        self.test_name = test_name
        self.passed = 0
        self.failed = 0

    def assert_equal(self, a, b, msg=""):
        try:
            assert a == b, f"{msg}: {a} != {b}"
            self.passed += 1
            print(f"✅ {self.test_name}: {msg or 'assertion'} 通过")
            return True
        except AssertionError as e:
            print(f"❌ {self.test_name}: {e}")
            self.failed += 1
            return False

    def assert_true(self, condition, msg=""):
        try:
            assert condition, f"{msg}: condition is False"
            self.passed += 1
            print(f"✅ {self.test_name}: {msg or 'assertion'} 通过")
            return True
        except AssertionError as e:
            print(f"❌ {self.test_name}: {e}")
            self.failed += 1
            return False

    def assert_not_equal(self, a, b, msg=""):
        try:
            assert a != b, f"{msg}: {a} == {b}"
            self.passed += 1
            print(f"✅ {self.test_name}: {msg or 'assertion'} 通过")
            return True
        except AssertionError as e:
            print(f"❌ {self.test_name}: {e}")
            self.failed += 1
            return False

    def summary(self):
        total = self.passed + self.failed
        success_rate = (self.passed / total * 100) if total > 0 else 0
        print(f"\n📊 {self.test_name} 总结: {self.passed}/{total} 通过 ({success_rate:.1f}%)")
        return success_rate >= 80  # 80%通过率为合格

def test_data_models():
    """测试数据模型"""
    print("\n🔍 开始数据模型测试...")
    test = BaseTest("数据模型测试")

    # 测试ResultKind枚举
    test.assert_equal(ResultKind.CORRECT, "correct", "CORRECT枚举值")
    test.assert_equal(str(ResultKind.CORRECT), "🟩", "CORRECT显示")
    test.assert_equal(str(ResultKind.PRESENT), "🟨", "PRESENT显示")
    test.assert_equal(str(ResultKind.ABSENT), "⬜", "ABSENT显示")

    # 测试GuessResult
    result = GuessResult(0, 'A', ResultKind.CORRECT)
    test.assert_equal(result.slot, 0, "GuessResult slot")
    test.assert_equal(result.guess, 'A', "GuessResult guess")
    test.assert_equal(result.result, ResultKind.CORRECT, "GuessResult result")

    # 测试GuessResult.from_api_response
    api_data = {'slot': 1, 'guess': 'B', 'result': 'present'}
    result_from_api = GuessResult.from_api_response(api_data)
    test.assert_equal(result_from_api.slot, 1, "API响应解析slot")
    test.assert_equal(result_from_api.result, ResultKind.PRESENT, "API响应解析result")

    # 测试GameSession
    session = GameSession()
    test.assert_true(session.session_id != "", "GameSession ID生成")
    test.assert_equal(len(session.attempts), 0, "初始尝试次数为0")
    test.assert_equal(session.is_won, False, "初始未获胜")
    test.assert_equal(session.is_finished, False, "初始未结束")

    # 测试GameSession.add_attempt
    results = [GuessResult(i, 'A', ResultKind.ABSENT) for i in range(5)]
    session.add_attempt(results)
    test.assert_equal(len(session.attempts), 1, "添加尝试后次数为1")

    return test.summary()

def test_ai_engine():
    """测试AI引擎"""
    print("\n🤖 开始AI引擎测试...")
    test = BaseTest("AI引擎测试")

    ai = WordleAI()
    ai.reset_game()

    # 测试首词选择
    word = ai.choose_first_word()
    test.assert_equal(len(word), 5, "首词长度为5")
    test.assert_true(word.isupper(), "首词为大写")
    test.assert_true(word.isalpha(), "首词为字母")
    test.assert_equal(ai.attempt_count, 1, "选择首词后尝试次数为1")

    # 测试下一词选择
    next_word = ai.choose_next_word()
    test.assert_equal(len(next_word), 5, "下一词长度为5")
    test.assert_not_equal(next_word, word, "下一词与首词不同")
    test.assert_equal(ai.attempt_count, 2, "选择下一词后尝试次数为2")

    # 测试约束条件更新
    results = [
        GuessResult(0, 'A', ResultKind.CORRECT),
        GuessResult(1, 'B', ResultKind.PRESENT),
        GuessResult(2, 'C', ResultKind.ABSENT),
        GuessResult(3, 'D', ResultKind.ABSENT),
        GuessResult(4, 'E', ResultKind.ABSENT)
    ]
    ai.analyze_feedback("ABCDE", results)
    
    test.assert_true(0 in ai.constraints.confirmed, "确认位置记录")
    test.assert_equal(ai.constraints.confirmed[0], 'a', "确认字母记录")
    test.assert_true('b' in ai.constraints.present, "存在字母记录")
    test.assert_true('c' in ai.constraints.absent, "不存在字母记录")

    # 测试词库大小
    test.assert_true(len(ai.word_bank) > 500, "词库大小合理")

    return test.summary()

def test_api_client():
    """测试API客户端"""
    print("\n🌐 开始API客户端测试...")
    test = BaseTest("API客户端测试")

    client = WordleAPIClient()

    # 测试基础属性
    test.assert_true(client.base_url.startswith('https://'), "API基础URL正确")
    test.assert_true(client.timeout > 0, "超时设置合理")
    test.assert_true(client.max_retries > 0, "重试次数设置合理")

    # 测试输入验证
    try:
        client.guess_daily("ABC")  # 长度错误
        test.assert_true(False, "应该抛出长度错误异常")
    except WordleAPIError:
        test.assert_true(True, "正确处理长度错误")

    try:
        client.guess_daily("12345")  # 非字母
        test.assert_true(False, "应该抛出非字母错误异常")
    except WordleAPIError:
        test.assert_true(True, "正确处理非字母错误")

    try:
        client.guess_word("ABC", "HELLO")  # 目标词长度错误
        test.assert_true(False, "应该抛出目标词长度错误异常")
    except WordleAPIError:
        test.assert_true(True, "正确处理目标词长度错误")

    return test.summary()

def test_game_manager():
    """测试游戏管理器"""
    print("\n🎮 开始游戏管理器测试...")
    test = BaseTest("游戏管理器测试")

    manager = GameManager()

    # 测试基础属性
    test.assert_true(hasattr(manager, 'client'), "游戏管理器有API客户端")
    test.assert_true(hasattr(manager, 'ai'), "游戏管理器有AI引擎")
    test.assert_true(isinstance(manager.client, WordleAPIClient), "API客户端类型正确")
    test.assert_true(isinstance(manager.ai, WordleAI), "AI引擎类型正确")

    # 测试方法存在性
    test.assert_true(hasattr(manager, 'play_daily_game'), "有每日游戏方法")
    test.assert_true(hasattr(manager, 'play_word_game'), "有指定单词游戏方法")
    test.assert_true(hasattr(manager, 'play_random_game'), "有随机游戏方法")

    return test.summary()

def run_standard_tests():
    """运行所有标准库测试"""
    print("🧪 开始标准库基础测试...")
    print("=" * 60)
    
    results = []
    results.append(test_data_models())
    results.append(test_ai_engine())
    results.append(test_api_client())
    results.append(test_game_manager())
    
    passed_tests = sum(results)
    total_tests = len(results)
    success_rate = (passed_tests / total_tests * 100) if total_tests > 0 else 0
    
    print(f"\n📈 标准库测试总结: {passed_tests}/{total_tests} 测试组通过 ({success_rate:.1f}%)")
    return success_rate

if __name__ == "__main__":
    run_standard_tests()
