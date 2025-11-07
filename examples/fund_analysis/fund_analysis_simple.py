#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
简化版基金分析脚本 - 使用 EvoAgentX + 基金数据

无需配置工作流，快速上手版本
适合第一次使用 EvoAgentX 的用户

使用方法:
    python fund_analysis_simple.py 159601

需要设置环境变量:
    export OPENAI_API_KEY="your-key-here"
"""

import sys
import os
from pathlib import Path
from datetime import datetime

# 添加项目路径
sys.path.insert(0, str(Path(__file__).parent.parent.parent))

from fund_data_fetcher import FundDataFetcher
from evoagentx.models import OpenAILLMConfig, OpenAILLM
from evoagentx.agents import Agent
from evoagentx.actions import Action


class FundAnalysisAction(Action):
    """基金分析 Action - 读取数据并生成分析报告"""

    def __init__(self):
        super().__init__(
            name="analyze_fund",
            description="分析基金数据并生成投资建议报告"
        )

    def execute(self, fund_code: str, data_dir: str, llm) -> dict:
        """
        执行基金分析

        Args:
            fund_code: 基金代码
            data_dir: 数据目录
            llm: 语言模型

        Returns:
            dict: 分析结果
        """
        print(f"\n🔍 开始分析基金 {fund_code}...")

        # 1. 读取所有数据文件
        data_dir_path = Path(data_dir)
        data_files = list(data_dir_path.glob("*.csv"))

        if not data_files:
            return {
                "error": f"未找到数据文件，请先运行数据抓取: python fund_data_fetcher.py"
            }

        print(f"📂 找到 {len(data_files)} 个数据文件")

        # 2. 读取并汇总数据
        data_summary = self._read_and_summarize_data(data_files)

        # 3. 构建分析提示词
        analysis_prompt = self._build_analysis_prompt(fund_code, data_summary)

        # 4. 调用 LLM 生成分析报告
        print("🤖 正在生成分析报告...")
        response = llm.generate(prompt=analysis_prompt)

        # 5. 保存报告
        report_path = data_dir_path.parent / f"fund_analysis_report_{fund_code}.md"
        with open(report_path, 'w', encoding='utf-8') as f:
            f.write(response)

        print(f"✅ 报告已保存: {report_path}")

        return {
            "fund_code": fund_code,
            "report": response,
            "report_path": str(report_path)
        }

    def _read_and_summarize_data(self, data_files):
        """读取并汇总数据"""
        import pandas as pd

        summary = {}

        for file_path in data_files:
            try:
                df = pd.read_csv(file_path, encoding='utf-8-sig')

                file_name = file_path.stem

                if "nav" in file_name:
                    # 净值数据：取最近30天
                    summary['净值数据'] = df.tail(30).to_string(index=False)

                elif "basic_info" in file_name:
                    # 基本信息
                    summary['基本信息'] = df.to_string(index=False)

                elif "portfolio" in file_name:
                    # 持仓数据：前10大持仓
                    summary['持仓明细'] = df.head(10).to_string(index=False)

                elif "performance" in file_name:
                    # 业绩数据
                    summary['业绩表现'] = df.to_string(index=False)

            except Exception as e:
                print(f"⚠️ 读取文件失败 {file_path.name}: {e}")

        return summary

    def _build_analysis_prompt(self, fund_code, data_summary):
        """构建分析提示词"""
        prompt = f"""# 基金分析任务

你是一位专业的基金分析师，请根据以下数据对基金 {fund_code} 进行全面分析。

## 数据概览

"""

        for data_type, data_content in data_summary.items():
            prompt += f"### {data_type}\n```\n{data_content}\n```\n\n"

        prompt += """

## 分析要求

请生成一份专业的基金分析报告，包括以下部分：

### 1. 基金概况
- 基金名称、代码、类型
- 当前净值、规模
- 成立时间、基金经理

### 2. 业绩表现分析
- 近期收益率（1周、1月、3月、1年）
- 与同类基金对比
- 历史业绩稳定性

### 3. 持仓分析（如有数据）
- 前十大持仓股票
- 行业分布
- 持仓集中度风险

### 4. 风险评估
- 波动性分析
- 最大回撤
- 风险等级评定

### 5. 投资建议
- 适合投资者类型
- 建议持有期限
- 买入/持有/卖出建议
- 风险提示

## 输出格式

请使用 Markdown 格式输出，使用表格和列表使报告更清晰。

---

请开始分析：
"""

        return prompt


def main():
    """主函数"""
    print("=" * 70)
    print("🚀 EvoAgentX 基金分析工具（简化版）")
    print("=" * 70)

    # 1. 获取基金代码
    if len(sys.argv) > 1:
        fund_code = sys.argv[1]
    else:
        fund_code = input("\n请输入基金代码（如 159601 白酒ETF）: ").strip()

    if not fund_code:
        print("❌ 请输入有效的基金代码")
        sys.exit(1)

    # 2. 检查并获取数据
    data_dir = Path(fund_code) / "data"

    if not data_dir.exists() or not list(data_dir.glob("*.csv")):
        print(f"\n📥 未找到数据，开始获取基金 {fund_code} 的数据...")
        fetcher = FundDataFetcher(fund_code, fund_type="etf")
        fetcher.fetch_all_data()
    else:
        print(f"\n✅ 找到现有数据: {data_dir}")

    # 3. 配置 LLM
    print("\n⚙️ 配置语言模型...")

    # 从环境变量读取 API Key
    api_key = os.getenv("OPENAI_API_KEY")

    if not api_key:
        print("\n⚠️ 未找到 OPENAI_API_KEY 环境变量")
        print("\n有两种方式配置:")
        print("1. 设置环境变量:")
        print("   export OPENAI_API_KEY='your-key-here'")
        print("\n2. 或者直接输入（不推荐，仅用于测试）:")
        api_key = input("请输入 OpenAI API Key: ").strip()

        if not api_key:
            print("❌ 未配置 API Key，无法继续")
            sys.exit(1)

    # 配置模型
    llm_config = OpenAILLMConfig(
        model="gpt-4o-mini",
        openai_key=api_key,
        stream=True,
        output_response=True,
        max_tokens=4000
    )

    llm = OpenAILLM(config=llm_config)

    print(f"✅ 语言模型配置成功: {llm_config.model}")

    # 4. 执行分析
    print(f"\n{'='*70}")
    print("📊 开始分析...")
    print(f"{'='*70}")

    action = FundAnalysisAction()
    result = action.execute(
        fund_code=fund_code,
        data_dir=str(data_dir),
        llm=llm
    )

    # 5. 输出结果
    if "error" in result:
        print(f"\n❌ 错误: {result['error']}")
    else:
        print(f"\n{'='*70}")
        print("✅ 分析完成！")
        print(f"{'='*70}")
        print(f"\n📄 报告路径: {result['report_path']}")
        print(f"\n可以使用以下命令查看报告:")
        print(f"   cat {result['report_path']}")
        print(f"   或用文本编辑器打开")


if __name__ == "__main__":
    main()
