# ⚡ 5分钟快速上手指南

## 🎯 目标
用 EvoAgentX 分析基金，生成投资分析报告

---

## 📝 步骤

### 1️⃣ 打开终端，进入目录

```bash
cd /home/user/EvoAgentX/examples/fund_analysis
```

---

### 2️⃣ 设置 OpenAI API Key

**选择一种方式**:

#### 方式 A: 临时设置（推荐）
```bash
export OPENAI_API_KEY="sk-your-api-key-here"
```

#### 方式 B: 永久设置
```bash
echo 'export OPENAI_API_KEY="sk-your-api-key-here"' >> ~/.bashrc
source ~/.bashrc
```

#### 方式 C: 使用 .env 文件
```bash
echo 'OPENAI_API_KEY=sk-your-api-key-here' > .env
```

---

### 3️⃣ 运行分析

**方法 1: 直接分析（使用模拟数据）**

```bash
python3 fund_analysis_simple.py 159601
```

这会:
1. ✅ 自动生成模拟数据（如果 akshare 未安装）
2. ✅ 调用 GPT 分析基金
3. ✅ 生成 Markdown 报告

**预期输出**:
```
🚀 EvoAgentX 基金分析工具（简化版）
======================================================================

✅ 找到现有数据: 159601/data

⚙️ 配置语言模型...
✅ 语言模型配置成功: gpt-4o-mini

======================================================================
📊 开始分析...
======================================================================

🔍 开始分析基金 159601...
📂 找到 4 个数据文件
🤖 正在生成分析报告...
[GPT 输出...]
✅ 报告已保存: 159601/fund_analysis_report_159601.md

✅ 分析完成！
```

**查看报告**:
```bash
cat 159601/fund_analysis_report_159601.md
```

---

**方法 2: 先获取真实数据，再分析**

```bash
# Step 1: 安装 akshare（可选）
pip3 install akshare

# Step 2: 获取真实数据
python3 fund_data_fetcher.py
# 输入基金代码: 159601
# 输入基金类型: etf

# Step 3: 分析
python3 fund_analysis_simple.py 159601
```

---

## 🔥 常用基金代码

直接复制粘贴运行：

```bash
# 白酒 ETF
python3 fund_analysis_simple.py 159601

# 创业板 ETF
python3 fund_analysis_simple.py 159915

# 沪深300 ETF
python3 fund_analysis_simple.py 510300

# 证券 ETF
python3 fund_analysis_simple.py 512880

# 纳斯达克 ETF
python3 fund_analysis_simple.py 159941
```

---

## 🎉 完成！

你已经成功使用 EvoAgentX 分析基金了！

**下一步**:

1. 📖 阅读 [README.md](README.md) 了解更多功能
2. 🔧 修改分析提示词定制报告
3. 🚀 集成到你的投资工作流

---

## ❓ 遇到问题？

### 问题 1: 没有 API Key

**解决**:
- 使用本地模型（无需 API Key）
- 申请 OpenAI API Key: https://platform.openai.com/api-keys

### 问题 2: 网络问题

**解决**:
- 程序会自动使用模拟数据
- 数据仍然可以正常分析

### 问题 3: 报告是英文的

**解决**:
在提示词中添加 "请使用中文输出"（稍后发布更新）

---

## 💡 提示

- ✅ 首次运行会自动创建数据文件夹
- ✅ 模拟数据足够用于测试和学习
- ✅ 安装 akshare 后可获取真实数据
- ✅ 报告以 Markdown 格式保存，可用任何文本编辑器打开

---

**开始你的智能投资之旅！** 🚀📈
