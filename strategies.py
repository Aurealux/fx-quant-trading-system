"""Core scoring helpers. Paper-trading / research only; no live orders."""
from __future__ import annotations

MASTERS = ['乔治·索罗斯', '斯坦利·德鲁肯米勒', '布鲁斯·柯夫纳', '保罗·都铎·琼斯', '安德鲁·克里格', '比尔·利普舒茨', '路易斯·培根', '艾伦·霍华德', '迈克尔·普拉特', '吉姆·罗杰斯']
UNIVERSE = ['EURUSD', 'USDJPY', 'GBPUSD', 'AUDUSD', 'USDCAD', 'USDCHF', 'NZDUSD', 'EURJPY', 'GBPJPY', 'XAUUSD']
RULES = ['趋势跟踪', '央行政策与利率差', '突破确认后入场', '严格止损与仓位上限', '重大数据公布前降低仓位']


def moving_average(values: list[float], window: int) -> float:
    if window <= 0:
        raise ValueError("window must be positive")
    sample = values[-window:]
    return sum(sample) / len(sample)


def momentum(values: list[float], lookback: int = 20) -> float:
    if len(values) <= lookback or values[-lookback - 1] == 0:
        return 0.0
    return values[-1] / values[-lookback - 1] - 1.0


def fx_trend_score(**kwargs: float) -> float:
    """Return a simple 0-100 research score from named factors.

    Unknown factors are ignored so beginners can add data gradually.
    Positive factors raise the score; risk factors lower it.
    """
    positive = ["roe", "fcf_yield", "moat", "growth", "trend", "carry", "liquidity"]
    negative = ["debt", "peg", "volatility", "drawdown"]
    score = 50.0
    for key in positive:
        score += float(kwargs.get(key, 0.0))
    for key in negative:
        score -= float(kwargs.get(key, 0.0))
    return max(0.0, min(100.0, score))


def position_size(capital: float, risk_pct: float, stop_distance_pct: float) -> float:
    """Risk-based position size. Example: risk 1% with a 5% stop."""
    if capital <= 0 or risk_pct <= 0 or stop_distance_pct <= 0:
        return 0.0
    return capital * risk_pct / stop_distance_pct
