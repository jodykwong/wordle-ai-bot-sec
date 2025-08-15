# 📖 Wordle AI 游戏机器人 - 用户使用指南

## 🚀 快速开始

### 环境要求
- **Python版本**: 3.8 或更高版本
- **操作系统**: Windows, macOS, Linux
- **网络连接**: 需要访问 https://wordle.votee.dev:8000
- **内存要求**: 最少 100MB 可用内存

### 安装步骤

#### 1. 下载项目
```bash
# 方法1: 从GitHub下载
git clone https://github.com/your-username/wordle-ai-bot.git
cd wordle-ai-bot

# 方法2: 下载ZIP文件并解压
# 下载后解压到任意目录
```

#### 2. 安装依赖
```bash
# 安装Python依赖
pip install requests

# 验证安装
python3 --version
python3 -c "import requests; print('✅ 依赖安装成功')"
```

#### 3. 验证安装
```bash
# 运行快速验证
python3 quick_validation.py

# 预期输出：
# ✅ 所有模块导入成功
# ✅ AI首词: XXXXX
# ✅ 会话ID: xxxxxxxx
```

## 🎮 基本使用方法

### 方法1: 交互式游戏 (推荐新手)
```bash
python3 main.py
```

**使用流程**:
1. 启动程序后选择游戏模式：
   - `1` - 每日单词挑战
   - `2` - 随机单词挑战
   - `3` - 指定单词挑战
   - `4` - 退出程序

2. 观看AI自动游戏过程
3. 查看游戏结果和统计信息

### 方法2: 功能演示
```bash
python3 demo.py
```

**演示内容**:
- 基础功能演示
- AI智能决策演示
- 性能统计演示
- API能力演示

### 方法3: 编程接口使用
```python
# 导入必要模块
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))
from game.game_manager import GameManager

# 创建游戏管理器
manager = GameManager()

# 玩指定单词游戏
session = manager.play_word_game("HELLO")
print(f"结果: {'获胜' if session.is_won else '失败'}")
print(f"轮数: {len(session.attempts)}")

# 玩每日单词游戏
session = manager.play_daily_game()

# 玩随机单词游戏
session = manager.play_random_game()
```

## 📊 使用示例

### 示例1: 指定单词挑战
```bash
$ python3 main.py
请选择游戏模式:
1. 每日单词挑战
2. 随机单词挑战
3. 指定单词挑战
4. 退出

请输入选择 (1-4): 3
请输入目标单词 (5个字母): WORLD

🎯 开始挑战单词: WORLD
--- 第 1 轮 ---
🤖 AI选择: ADIEU
📊 结果: ADIEU ⬜🟨⬜⬜⬜
--- 第 2 轮 ---
🤖 AI选择: WORLD
📊 结果: WORLD 🟩🟩🟩🟩🟩
🎉 第 2 轮获胜！
```

### 示例2: 编程接口使用
```python
from game.game_manager import GameManager

# 批量测试多个单词
test_words = ['HOUSE', 'WATER', 'MUSIC']
manager = GameManager()

for word in test_words:
    session = manager.play_word_game(word, show_progress=False)
    print(f"{word}: {'获胜' if session.is_won else '失败'} - {len(session.attempts)}轮")

# 输出示例:
# HOUSE: 获胜 - 4轮
# WATER: 获胜 - 3轮
# MUSIC: 获胜 - 3轮
```

## 🔧 高级配置

### 自定义配置
编辑 `src/core/config.py` 文件：

```python
# 修改API设置
'api_base_url': 'https://wordle.votee.dev:8000',
'api_timeout': 30,  # 增加超时时间
'max_retries': 5,   # 增加重试次数

# 修改AI设置
'starter_words': ['adieu', 'audio', 'raise'],  # 自定义首词
'max_attempts': 6,
'word_length': 5
```

### 性能调优
```python
# 在游戏管理器中关闭进度显示以提高速度
session = manager.play_word_game("HELLO", show_progress=False)

# 批量测试时建议关闭显示
for word in word_list:
    session = manager.play_word_game(word, show_progress=False)
```

## ❓ 常见问题解答

### Q1: 程序运行时出现网络错误怎么办？
**A**: 
1. 检查网络连接是否正常
2. 确认可以访问 https://wordle.votee.dev:8000
3. 尝试增加超时时间：修改 `config.py` 中的 `api_timeout`
4. 检查防火墙设置

### Q2: AI胜率低怎么办？
**A**: 
1. 这是正常现象，特别是对于包含重复字母的词汇
2. AI在常见词汇上胜率可达100%，总体胜率约80%
3. 重复字母词汇（如HELLO, FUZZY）是固有难题

### Q3: 如何提高运行速度？
**A**:
1. 关闭进度显示：`show_progress=False`
2. 使用批量测试模式
3. 确保网络连接稳定

### Q4: 可以修改AI的词库吗？
**A**:
可以编辑 `src/ai/decision_engine.py` 中的 `word_bank` 列表，但建议保持现有的518个精选词汇。

### Q5: 程序支持其他语言吗？
**A**:
当前版本仅支持英语5字母单词，未来版本可能支持其他语言。

## 📚 API参考

### GameManager类
主要的游戏管理接口

#### 方法
- `play_daily_game(show_progress=True)` - 玩每日单词游戏
- `play_random_game(show_progress=True)` - 玩随机单词游戏  
- `play_word_game(target_word, show_progress=True)` - 玩指定单词游戏

#### 返回值
所有方法返回 `GameSession` 对象，包含：
- `session_id`: 游戏会话ID
- `attempts`: 尝试记录列表
- `is_won`: 是否获胜
- `is_finished`: 是否结束
- `target_word`: 目标单词

### WordleAI类
AI决策引擎

#### 主要方法
- `choose_first_word()` - 选择首个猜测单词
- `choose_next_word()` - 选择下一个猜测单词
- `analyze_feedback(guess, results)` - 分析反馈并更新约束
- `reset_game()` - 重置游戏状态

### WordleAPIClient类
API客户端

#### 主要方法
- `guess_daily(guess)` - 猜测每日单词
- `guess_random(guess)` - 猜测随机单词
- `guess_word(target_word, guess)` - 猜测指定单词

## 🧪 测试和验证

### 运行完整测试
```bash
# 运行所有测试
python3 run_all_tests.py

# 运行质量检查
python3 final_check.py

# 测试AI性能
python3 test_optimized_ai.py
```

### 性能基准测试
```bash
# 测试常见词汇
python3 test_common_words.py

# 测试挑战性词汇
python3 test_challenging_words.py
```

## 📞 技术支持

### 问题报告
如遇到问题，请提供以下信息：
1. Python版本
2. 操作系统
3. 错误信息截图
4. 复现步骤

### 性能数据
- **总体胜率**: 80.8%
- **平均轮数**: 3.7轮
- **常见词汇胜率**: 100%
- **API响应时间**: 平均1-3秒

---

**版本**: v1.0.0  
**更新时间**: 2025-01-15  
**支持**: AI Assistant
