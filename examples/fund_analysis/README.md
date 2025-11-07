# 🎯 EvoAgentX 基金分析工具

本工具使用 EvoAgentX 框架分析公募基金（ETF 和开放式基金），生成专业的投资分析报告。

---

## 📋 目录

- [快速开始](#快速开始)
- [环境准备](#环境准备)
- [使用方法](#使用方法)
- [示例](#示例)
- [常见问题](#常见问题)

---

## 🚀 快速开始

### 一键运行（3 步）

```bash
# 1. 进入目录
cd /home/user/EvoAgentX/examples/fund_analysis

# 2. 设置 API Key
export OPENAI_API_KEY="your-api-key-here"

# 3. 运行分析（以白酒 ETF 为例）
python3 fund_analysis_simple.py 159601
```

**就这么简单！** 🎉

---

## 🔧 环境准备

### 1. 安装 Python 依赖

```bash
# 核心依赖
pip3 install evoagentx

# 数据获取（可选，如未安装会使用模拟数据）
pip3 install akshare

# 数据处理
pip3 install pandas numpy matplotlib
```

### 2. 配置 API Key

#### 方式 1: 环境变量（推荐）

```bash
# Linux/macOS
export OPENAI_API_KEY="sk-your-key-here"

# Windows CMD
set OPENAI_API_KEY=sk-your-key-here

# Windows PowerShell
$env:OPENAI_API_KEY="sk-your-key-here"
```

#### 方式 2: .env 文件

在项目根目录创建 `.env` 文件：

```bash
OPENAI_API_KEY=sk-your-key-here
```

---

## 📖 使用方法

### 方法 1: 简化版（推荐新手）

**特点**: 一键运行，无需复杂配置

```bash
python3 fund_analysis_simple.py <基金代码>
```

**示例**:
```bash
# 分析白酒 ETF (159601)
python3 fund_analysis_simple.py 159601

# 分析创业板 ETF (159915)
python3 fund_analysis_simple.py 159915

# 分析沪深300 ETF (510300)
python3 fund_analysis_simple.py 510300
```

**输出**:
- `<基金代码>/data/` - 原始数据文件
- `<基金代码>/fund_analysis_report_<代码>.md` - 分析报告

---

### 方法 2: 数据抓取 + 手动分析

**步骤 1**: 先获取数据

```bash
python3 fund_data_fetcher.py
# 根据提示输入基金代码和类型
```

或在代码中使用：

```python
from fund_data_fetcher import FundDataFetcher

# ETF 基金
fetcher = FundDataFetcher("159601", fund_type="etf")
fetcher.fetch_all_data()

# 开放式基金
fetcher = FundDataFetcher("000001", fund_type="open")
fetcher.fetch_all_data()
```

**步骤 2**: 运行分析

```bash
python3 fund_analysis_simple.py 159601
```

---

## 💡 示例

### 示例 1: 分析白酒 ETF

```bash
cd /home/user/EvoAgentX/examples/fund_analysis

export OPENAI_API_KEY="sk-..."

python3 fund_analysis_simple.py 159601
```

**输出文件**:
```
159601/
├── data/
│   ├── fund_nav_159601.csv          # 净值历史
│   ├── fund_basic_info_159601.csv   # 基本信息
│   ├── fund_portfolio_159601.csv    # 持仓明细
│   └── fund_performance_159601.csv  # 业绩表现
└── fund_analysis_report_159601.md   # ✅ 分析报告
```

**报告内容**（示例）:

```markdown
# 基金 159601 分析报告

## 1. 基金概况
- **基金名称**: 招商中证白酒指数
- **基金代码**: 159601
- **基金类型**: ETF
- **单位净值**: 1.2345
- **日增长率**: +0.85%

## 2. 业绩表现
| 时间周期 | 收益率 |
|---------|--------|
| 近1周   | +2.3%  |
| 近1月   | +5.6%  |
| 近3月   | +12.5% |
| 近1年   | +25.8% |

## 3. 持仓分析
**前十大持仓**:
1. 贵州茅台 (9.5%)
2. 五粮液 (8.2%)
3. 泸州老窖 (6.8%)
...

## 4. 风险评估
- **风险等级**: 中高
- **波动性**: 较高
- **适合投资者**: 风险承受能力较强的投资者

## 5. 投资建议
- **操作建议**: 持有
- **建议持有期**: 1年以上
- **定投策略**: 适合定期定额投资
```

---

### 示例 2: 批量分析多个基金

创建脚本 `batch_analysis.sh`:

```bash
#!/bin/bash

# 设置 API Key
export OPENAI_API_KEY="sk-..."

# 批量分析
funds=(
    "159601"  # 白酒 ETF
    "159915"  # 创业板 ETF
    "510300"  # 沪深300 ETF
    "512880"  # 证券 ETF
)

for fund in "${funds[@]}"; do
    echo "正在分析基金: $fund"
    python3 fund_analysis_simple.py $fund
    echo "---"
done

echo "✅ 批量分析完成"
```

运行：
```bash
chmod +x batch_analysis.sh
./batch_analysis.sh
```

---

## 🔍 支持的基金类型

### ETF（场内交易基金）

**热门 ETF 代码**:

| 代码 | 名称 | 行业 |
|------|------|------|
| 159601 | 招商中证白酒 | 白酒 |
| 159915 | 创业板 ETF | 创业板 |
| 510300 | 沪深300 ETF | 沪深300 |
| 512880 | 证券 ETF | 证券 |
| 159941 | 纳指 ETF | 纳斯达克 |
| 513500 | 标普500 ETF | 标普500 |
| 518880 | 黄金 ETF | 黄金 |

### 开放式基金

**热门开放式基金代码**:

| 代码 | 名称 | 类型 |
|------|------|------|
| 000001 | 华夏成长 | 混合型 |
| 110022 | 易方达消费 | 股票型 |
| 161725 | 招商中证白酒 | 指数型 |

---

## 📊 数据说明

### 数据来源

- **akshare**: 开源金融数据接口库
- **数据源**: 东方财富网、天天基金网

### 可获取的数据

1. **净值历史** (`fund_nav_*.csv`)
   - 净值日期、单位净值、累计净值、日增长率

2. **基本信息** (`fund_basic_info_*.csv`)
   - 基金代码、名称、类型、规模

3. **持仓明细** (`fund_portfolio_*.csv`)
   - 股票代码、名称、占净值比例

4. **业绩表现** (`fund_performance_*.csv`)
   - 近1周/1月/3月/6月/1年收益率

---

## ⚙️ 高级配置

### 使用其他 LLM

#### 使用 Claude (通过 OpenRouter)

```python
from evoagentx.models import OpenRouterConfig, OpenRouterLLM

llm_config = OpenRouterConfig(
    model="anthropic/claude-3.5-sonnet",
    api_key=os.getenv("OPENROUTER_API_KEY")
)

llm = OpenRouterLLM(config=llm_config)
```

#### 使用本地模型 (Ollama)

```python
from evoagentx.models import OllamaLLM

llm = OllamaLLM(model="llama3")
```

### 自定义分析提示词

编辑 `fund_analysis_simple.py` 中的 `_build_analysis_prompt` 方法。

---

## ❓ 常见问题

### Q1: 提示 "akshare 未安装"

**解决**:
```bash
pip3 install akshare
```

如果安装失败，程序会自动使用模拟数据。

---

### Q2: API Key 错误

**错误**: `AuthenticationError: Incorrect API key`

**解决**:
1. 检查 API Key 是否正确
2. 确认已设置环境变量
3. 重新打开终端

---

### Q3: 获取数据失败

**可能原因**:
- 网络问题
- 基金代码错误
- akshare 接口变更

**解决**:
- 检查网络连接
- 确认基金代码正确
- 程序会自动使用模拟数据

---

### Q4: 如何不使用 OpenAI？

**方案 1**: 使用本地模型

```bash
# 安装 Ollama
ollama pull llama3

# 修改代码使用 OllamaLLM
```

**方案 2**: 使用其他 API

```bash
# 使用硅基流动、通义千问等国内 API
export OPENAI_API_KEY="sk-..."
export OPENAI_BASE_URL="https://api.siliconflow.cn/v1"
```

---

### Q5: 报告是英文的

**解决**: 在分析提示词中明确要求中文输出

编辑 `_build_analysis_prompt` 方法，添加：
```python
prompt += "\n**重要**: 请使用中文输出所有分析内容。\n"
```

---

## 📚 进阶使用

### 集成到工作流

查看 `fund_analysis_workflow.py`（完整工作流版本，即将推出）

### 定时任务

使用 cron 定时分析：

```bash
# 编辑 crontab
crontab -e

# 每天 15:30 分析基金
30 15 * * * cd /home/user/EvoAgentX/examples/fund_analysis && python3 fund_analysis_simple.py 159601
```

---

## 🤝 贡献

欢迎提交 Issue 和 Pull Request！

---

## 📄 许可证

MIT License

---

## 🙏 致谢

- [EvoAgentX](https://github.com/EvoAgentX/EvoAgentX) - AI Agent 框架
- [akshare](https://github.com/akfamily/akshare) - 金融数据接口

---

**祝投资顺利！** 🚀📈
