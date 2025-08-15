#!/usr/bin/env python3
"""
Wordle AI 游戏机器人 - 综合测试套件
v3.5模板混合测试策略：标准库测试 + MCP集成测试
"""

import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'tests'))

from test_suite import run_standard_tests
from integration_tests import run_integration_tests

def main():
    print("🚀 Wordle AI 游戏机器人 - 综合测试开始")
    print("=" * 70)
    print("📋 测试策略: v3.5模板混合测试策略")
    print("   - 标准库基础测试 (预计8分钟)")
    print("   - MCP集成测试 (预计7分钟)")
    print("=" * 70)
    
    # 第1阶段：标准库基础测试
    print("\n🔧 第1阶段：标准库基础测试")
    standard_success_rate = run_standard_tests()
    
    print("\n" + "="*50)
    
    # 第2阶段：MCP集成测试
    print("\n🌐 第2阶段：MCP集成测试")
    integration_success_rate = run_integration_tests()
    
    # 综合测试报告
    print("\n" + "="*70)
    print("📊 综合测试报告")
    print("=" * 70)
    print(f"📈 标准库测试成功率: {standard_success_rate:.1f}%")
    print(f"📈 MCP集成测试成功率: {integration_success_rate:.1f}%")
    
    overall_success_rate = (standard_success_rate + integration_success_rate) / 2
    print(f"📈 整体测试成功率: {overall_success_rate:.1f}%")
    
    # 测试结论
    if overall_success_rate >= 90:
        print("🎉 测试结论: 优秀 - 系统完全就绪，可投入生产")
    elif overall_success_rate >= 80:
        print("✅ 测试结论: 良好 - 系统基本就绪，建议小规模测试")
    elif overall_success_rate >= 70:
        print("⚠️  测试结论: 一般 - 系统需要优化后再投入使用")
    else:
        print("❌ 测试结论: 不合格 - 系统需要重大修复")
    
    # v3.5模板测试策略总结
    print("\n🔍 v3.5模板测试策略总结:")
    print("✅ 标准库测试: 无外部依赖，快速验证核心功能")
    print("✅ MCP集成测试: 真实环境验证，确保端到端可用性")
    print("✅ 混合策略: 平衡了测试速度和覆盖率")
    print("✅ 实用性: 适合快速迭代和生产部署")
    
    return overall_success_rate >= 80

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)
