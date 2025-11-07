#!/bin/bash
# 测试 EvoAgentX 基金分析环境设置

echo "========================================"
echo "🧪 EvoAgentX 基金分析环境测试"
echo "========================================"
echo ""

# 1. 检查 Python
echo "1️⃣ 检查 Python..."
if command -v python3 &> /dev/null; then
    PYTHON_VERSION=$(python3 --version)
    echo "   ✅ $PYTHON_VERSION"
else
    echo "   ❌ Python 未安装"
    exit 1
fi
echo ""

# 2. 检查 EvoAgentX
echo "2️⃣ 检查 EvoAgentX..."
if python3 -c "import evoagentx" 2>/dev/null; then
    EVOAGENTX_VERSION=$(python3 -c "import evoagentx; print(evoagentx.__version__)")
    echo "   ✅ EvoAgentX $EVOAGENTX_VERSION 已安装"
else
    echo "   ❌ EvoAgentX 未安装"
    echo "   💡 运行: pip3 install evoagentx"
    exit 1
fi
echo ""

# 3. 检查 pandas
echo "3️⃣ 检查数据处理库..."
if python3 -c "import pandas" 2>/dev/null; then
    echo "   ✅ pandas 已安装"
else
    echo "   ⚠️  pandas 未安装，自动安装..."
    pip3 install pandas -q
fi
echo ""

# 4. 检查 akshare（可选）
echo "4️⃣ 检查 akshare（可选）..."
if python3 -c "import akshare" 2>/dev/null; then
    echo "   ✅ akshare 已安装（可获取真实数据）"
else
    echo "   ⚠️  akshare 未安装（将使用模拟数据）"
    echo "   💡 运行: pip3 install akshare"
fi
echo ""

# 5. 检查 API Key
echo "5️⃣ 检查 API Key..."
if [ -n "$OPENAI_API_KEY" ]; then
    KEY_PREFIX="${OPENAI_API_KEY:0:7}"
    echo "   ✅ OPENAI_API_KEY 已设置 ($KEY_PREFIX...)"
else
    echo "   ⚠️  OPENAI_API_KEY 未设置"
    echo "   💡 运行: export OPENAI_API_KEY='your-key-here'"
    echo ""
    echo "   或者使用本地模型（无需 API Key）"
fi
echo ""

# 6. 测试基金数据抓取模块
echo "6️⃣ 测试基金数据抓取模块..."
cd "$(dirname "$0")"
if python3 -c "from fund_data_fetcher import FundDataFetcher; f = FundDataFetcher('TEST001'); print('OK')" 2>/dev/null | grep -q "OK"; then
    echo "   ✅ 基金数据抓取模块正常"
else
    echo "   ❌ 基金数据抓取模块异常"
    exit 1
fi
echo ""

# 7. 生成测试数据
echo "7️⃣ 生成测试数据..."
if python3 -c "
from fund_data_fetcher import FundDataFetcher
import shutil
from pathlib import Path

# 清理旧测试数据
test_dir = Path('DEMO_FUND')
if test_dir.exists():
    shutil.rmtree(test_dir)

# 生成新测试数据
fetcher = FundDataFetcher('DEMO_FUND', fund_type='etf')
fetcher._generate_mock_nav_data()
fetcher._generate_mock_basic_info()
fetcher._generate_mock_portfolio()
fetcher._generate_mock_performance()
print('OK')
" 2>&1 | grep -q "OK"; then
    echo "   ✅ 测试数据生成成功"
    echo "   📁 位置: DEMO_FUND/data/"
else
    echo "   ❌ 测试数据生成失败"
    exit 1
fi
echo ""

# 总结
echo "========================================"
echo "✅ 环境测试完成！"
echo "========================================"
echo ""
echo "📖 下一步:"
echo "   1. 设置 API Key: export OPENAI_API_KEY='...'"
echo "   2. 运行分析: python3 fund_analysis_simple.py DEMO_FUND"
echo "   3. 查看报告: cat DEMO_FUND/fund_analysis_report_DEMO_FUND.md"
echo ""
echo "💡 快速开始:"
echo "   阅读 QUICKSTART.md 获取完整指南"
echo ""
