# fx-quant-trading-system

Forex quantitative trading system with market data, strategy backtesting, and risk management.

## 外汇量化交易系统：世界外汇高手派

流派：外汇宏观 / 趋势 / 套息

## 世界前 10 代表人物

1. 乔治·索罗斯
2. 斯坦利·德鲁肯米勒
3. 布鲁斯·柯夫纳
4. 保罗·都铎·琼斯
5. 安德鲁·克里格
6. 比尔·利普舒茨
7. 路易斯·培根
8. 艾伦·霍华德
9. 迈克尔·普拉特
10. 吉姆·罗杰斯

## 观察池

EURUSD, USDJPY, GBPUSD, AUDUSD, USDCAD, USDCHF, NZDUSD, EURJPY, GBPJPY, XAUUSD

## 量化规则

- 趋势跟踪
- 央行政策与利率差
- 突破确认后入场
- 严格止损与仓位上限
- 重大数据公布前降低仓位

## 运行

```bash
python3 main.py
```

## 说明

- 这是公开的研究与模拟交易入门代码。
- 不包含真实账户密钥，不会自动下单。
- 先回测和模拟交易，再考虑实盘。
- 不构成投资建议。


## 当前行情模拟交易

GitHub Actions 每 15 分钟运行一次 `paper_trader.py`，只抓当前行情，不下载历史行情。
模拟账户数据保存在本仓库的 `state.json` 和 `paper_log.csv`。
这是模拟交易，不会真实下单。
