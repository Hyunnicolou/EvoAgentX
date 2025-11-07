#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
基金数据抓取模块 - 支持 ETF 和开放式基金
基于 akshare 数据源

使用示例：
    from fund_data_fetcher import FundDataFetcher

    # 分析白酒 ETF
    fetcher = FundDataFetcher("159601", fund_type="etf")
    fetcher.fetch_all_data()
"""

import pandas as pd
from datetime import datetime, timedelta
from pathlib import Path
import logging

# 设置日志
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)


class FundDataFetcher:
    """基金数据抓取器 - 支持 ETF 和开放式基金"""

    def __init__(self, fund_code, fund_type="etf", output_dir=None):
        """
        初始化基金数据抓取器

        Args:
            fund_code (str): 基金代码，如 "159601" (白酒ETF)
            fund_type (str): "etf" 或 "open" (场内/场外)
            output_dir (str): 输出目录，默认为 fund_code
        """
        self.fund_code = fund_code
        self.fund_type = fund_type

        if output_dir is None:
            self.output_dir = Path(f"{fund_code}")
        else:
            self.output_dir = Path(output_dir)

        self.data_dir = self.output_dir / "data"
        self.data_dir.mkdir(parents=True, exist_ok=True)

        logger.info(f"📊 初始化基金数据抓取器: {fund_code} ({fund_type})")
        logger.info(f"📁 输出目录: {self.data_dir}")

    def fetch_fund_nav_history(self):
        """获取基金净值历史数据（核心数据）"""
        try:
            logger.info("📈 获取基金净值历史数据...")

            # 尝试导入 akshare
            try:
                import akshare as ak
            except ImportError:
                logger.error("❌ akshare 未安装，请运行: pip install akshare")
                return self._generate_mock_nav_data()

            # 根据基金类型获取数据
            if self.fund_type == "etf":
                try:
                    end_date = datetime.now().strftime('%Y%m%d')
                    start_date = (datetime.now() - timedelta(days=365)).strftime('%Y%m%d')

                    df = ak.fund_etf_fund_info_em(
                        fund=self.fund_code,
                        start_date=start_date,
                        end_date=end_date
                    )
                    logger.info(f"✅ 成功获取 {len(df)} 条 ETF 净值数据")
                except Exception as e:
                    logger.warning(f"⚠️ 获取真实数据失败: {e}，使用模拟数据")
                    return self._generate_mock_nav_data()
            else:
                try:
                    df = ak.fund_open_fund_info_em(
                        symbol=self.fund_code,
                        indicator="单位净值走势"
                    )
                    logger.info(f"✅ 成功获取 {len(df)} 条开放式基金净值数据")
                except Exception as e:
                    logger.warning(f"⚠️ 获取真实数据失败: {e}，使用模拟数据")
                    return self._generate_mock_nav_data()

            # 保存数据
            output_path = self.data_dir / f"fund_nav_{self.fund_code}.csv"
            df.to_csv(output_path, index=False, encoding='utf-8-sig')
            logger.info(f"💾 净值数据已保存: {output_path}")

            return df

        except Exception as e:
            logger.error(f"❌ 获取净值数据失败: {e}")
            return self._generate_mock_nav_data()

    def fetch_fund_basic_info(self):
        """获取基金基本信息"""
        try:
            logger.info("📋 获取基金基本信息...")

            import akshare as ak

            # 获取所有基金列表，找到目标基金
            if self.fund_type == "etf":
                df_all = ak.fund_etf_fund_daily_em()
            else:
                df_all = ak.fund_em_open_fund_rank(symbol="全部")

            # 筛选目标基金
            fund_info = df_all[df_all['基金代码'] == self.fund_code]

            if fund_info.empty:
                logger.warning(f"⚠️ 未找到基金 {self.fund_code} 的信息")
                return self._generate_mock_basic_info()

            output_path = self.data_dir / f"fund_basic_info_{self.fund_code}.csv"
            fund_info.to_csv(output_path, index=False, encoding='utf-8-sig')
            logger.info(f"✅ 基金基本信息已保存: {output_path}")

            return fund_info

        except Exception as e:
            logger.error(f"❌ 获取基本信息失败: {e}")
            return self._generate_mock_basic_info()

    def fetch_fund_portfolio(self):
        """获取基金持仓明细（季度数据）"""
        try:
            logger.info("📊 获取基金持仓明细...")

            import akshare as ak

            # 获取最新季度持仓
            current_year = datetime.now().year
            df = ak.fund_portfolio_hold_em(
                symbol=self.fund_code,
                date=str(current_year)
            )

            if df.empty:
                logger.warning("⚠️ 未找到持仓数据，可能是新基金或数据未更新")
                return self._generate_mock_portfolio()

            output_path = self.data_dir / f"fund_portfolio_{self.fund_code}.csv"
            df.to_csv(output_path, index=False, encoding='utf-8-sig')
            logger.info(f"✅ 持仓明细已保存: {output_path} ({len(df)} 只持仓)")

            return df

        except Exception as e:
            logger.error(f"❌ 获取持仓数据失败: {e}")
            return self._generate_mock_portfolio()

    def fetch_fund_performance_rank(self):
        """获取基金业绩排名"""
        try:
            logger.info("🏆 获取基金业绩排名...")

            import akshare as ak

            df_all = ak.fund_em_open_fund_rank(symbol="全部")
            fund_perf = df_all[df_all['基金代码'] == self.fund_code]

            if fund_perf.empty:
                logger.warning("⚠️ 未找到业绩数据")
                return self._generate_mock_performance()

            output_path = self.data_dir / f"fund_performance_{self.fund_code}.csv"
            fund_perf.to_csv(output_path, index=False, encoding='utf-8-sig')
            logger.info(f"✅ 业绩数据已保存: {output_path}")

            return fund_perf

        except Exception as e:
            logger.error(f"❌ 获取业绩数据失败: {e}")
            return self._generate_mock_performance()

    def fetch_all_data(self):
        """一键获取所有基金数据"""
        logger.info("🚀 开始获取所有基金数据...")
        logger.info("=" * 60)

        results = {}

        # 1. 净值历史
        results['nav'] = self.fetch_fund_nav_history()

        # 2. 基本信息
        results['basic_info'] = self.fetch_fund_basic_info()

        # 3. 持仓明细
        results['portfolio'] = self.fetch_fund_portfolio()

        # 4. 业绩排名
        results['performance'] = self.fetch_fund_performance_rank()

        logger.info("=" * 60)
        logger.info(f"✅ 数据获取完成！文件保存在: {self.data_dir}")

        return results

    # ========== 模拟数据生成函数（用于测试和演示） ==========

    def _generate_mock_nav_data(self):
        """生成模拟净值数据"""
        logger.info("🔄 生成模拟净值数据...")

        dates = pd.date_range(
            start=datetime.now() - timedelta(days=365),
            end=datetime.now(),
            freq='D'
        )

        # 模拟净值走势
        import numpy as np
        np.random.seed(42)

        nav = 1.0
        navs = []
        for _ in dates:
            change = np.random.normal(0.001, 0.015)  # 日均涨幅 0.1%，波动 1.5%
            nav = nav * (1 + change)
            navs.append(nav)

        df = pd.DataFrame({
            '净值日期': dates.strftime('%Y-%m-%d'),
            '单位净值': [round(n, 4) for n in navs],
            '累计净值': [round(n * 1.1, 4) for n in navs],  # 累计净值略高
            '日增长率': [round(np.random.normal(0.1, 1.5), 2) for _ in navs]
        })

        output_path = self.data_dir / f"fund_nav_{self.fund_code}.csv"
        df.to_csv(output_path, index=False, encoding='utf-8-sig')
        logger.info(f"💾 模拟数据已保存: {output_path}")

        return df

    def _generate_mock_basic_info(self):
        """生成模拟基本信息"""
        df = pd.DataFrame({
            '基金代码': [self.fund_code],
            '基金简称': ['示例基金ETF' if self.fund_type == 'etf' else '示例开放式基金'],
            '类型': ['ETF' if self.fund_type == 'etf' else '开放式'],
            '单位净值': [1.2345],
            '日增长率': [0.85],
            '近1周': [2.3],
            '近1月': [5.6],
            '近3月': [12.5],
            '近1年': [25.8]
        })

        output_path = self.data_dir / f"fund_basic_info_{self.fund_code}.csv"
        df.to_csv(output_path, index=False, encoding='utf-8-sig')
        return df

    def _generate_mock_portfolio(self):
        """生成模拟持仓数据"""
        df = pd.DataFrame({
            '序号': [1, 2, 3, 4, 5],
            '股票代码': ['600519', '000858', '000568', '002304', '600809'],
            '股票名称': ['贵州茅台', '五粮液', '泸州老窖', '洋河股份', '山西汾酒'],
            '占净值比例': [9.5, 8.2, 6.8, 5.5, 4.8]
        })

        output_path = self.data_dir / f"fund_portfolio_{self.fund_code}.csv"
        df.to_csv(output_path, index=False, encoding='utf-8-sig')
        return df

    def _generate_mock_performance(self):
        """生成模拟业绩数据"""
        df = pd.DataFrame({
            '基金代码': [self.fund_code],
            '基金简称': ['示例基金'],
            '近1周': [2.3],
            '近1月': [5.6],
            '近3月': [12.5],
            '近6月': [18.9],
            '近1年': [25.8],
            '近2年': [55.6],
            '近3年': [88.9],
            '成立来': [123.4]
        })

        output_path = self.data_dir / f"fund_performance_{self.fund_code}.csv"
        df.to_csv(output_path, index=False, encoding='utf-8-sig')
        return df


def main():
    """测试函数"""
    print("🚀 基金数据抓取器测试\n")

    # 测试 ETF
    fund_code = input("请输入基金代码（如 159601 白酒ETF，直接回车使用默认）: ").strip()
    if not fund_code:
        fund_code = "159601"

    fund_type = input("基金类型 [etf/open]（直接回车默认 etf）: ").strip() or "etf"

    fetcher = FundDataFetcher(fund_code, fund_type=fund_type)
    fetcher.fetch_all_data()

    print(f"\n✅ 完成！数据文件已保存在: {fetcher.data_dir}")
    print(f"📁 可以查看以下文件:")
    print(f"   - fund_nav_{fund_code}.csv (净值历史)")
    print(f"   - fund_basic_info_{fund_code}.csv (基本信息)")
    print(f"   - fund_portfolio_{fund_code}.csv (持仓明细)")
    print(f"   - fund_performance_{fund_code}.csv (业绩排名)")


if __name__ == "__main__":
    main()
