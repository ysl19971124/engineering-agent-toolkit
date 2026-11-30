#!/usr/bin/env python3
"""
Quantitative Finance Strategy Backtester & Pine Script Generator
Generates:
1. ohlcv_sample.csv - Standard OHLCV market dataset
2. tradingview_strategy.pine - TradingView Pine Script v5 strategy
3. strategy_metrics.json - Quant performance metrics (Sharpe, Drawdown, Win Rate)
"""

import json
import os
import numpy as np
import pandas as pd

def generate_ohlcv_and_backtest():
    np.random.seed(42)
    n_days = 250
    dates = pd.date_range(start="2026-01-01", periods=n_days, freq="B")
    
    # Geometric Brownian Motion for price simulation
    mu = 0.15 / 252
    sigma = 0.20 / np.sqrt(252)
    returns = np.random.normal(mu, sigma, n_days)
    price_series = 100 * np.exp(np.cumsum(returns))
    
    # Generate High, Low, Open, Close, Volume
    opens = price_series * (1 + np.random.normal(0, 0.003, n_days))
    highs = np.maximum(opens, price_series) * (1 + np.abs(np.random.normal(0, 0.008, n_days)))
    lows = np.minimum(opens, price_series) * (1 - np.abs(np.random.normal(0, 0.008, n_days)))
    closes = price_series
    volumes = np.random.randint(500000, 3000000, n_days)
    
    df = pd.DataFrame({
        "Date": dates.strftime("%Y-%m-%d"),
        "Open": np.round(opens, 2),
        "High": np.round(highs, 2),
        "Low": np.round(lows, 2),
        "Close": np.round(closes, 2),
        "Volume": volumes
    })
    
    output_dir = os.path.dirname(os.path.abspath(__file__))
    csv_path = os.path.join(output_dir, "ohlcv_sample.csv")
    df.to_csv(csv_path, index=False)
    print(f"[1/3] Generated OHLCV Dataset: {csv_path}")
    
    # Moving Averages & RSI calculation
    df["SMA20"] = df["Close"].rolling(window=20).mean()
    df["SMA50"] = df["Close"].rolling(window=50).mean()
    
    delta = df["Close"].diff()
    gain = (delta.where(delta > 0, 0)).rolling(window=14).mean()
    loss = (-delta.where(delta < 0, 0)).rolling(window=14).mean()
    rs = gain / (loss + 1e-9)
    df["RSI"] = 100 - (100 / (1 + rs))
    
    # Trading Signals: Golden Cross + RSI > 50
    df["Signal"] = 0
    df.loc[(df["SMA20"] > df["SMA50"]) & (df["RSI"] > 50), "Signal"] = 1
    df["Position"] = df["Signal"].shift(1).fillna(0)
    
    df["Daily_Return"] = df["Close"].pct_change().fillna(0)
    df["Strategy_Return"] = df["Position"] * df["Daily_Return"]
    df["Cumulative_Market"] = (1 + df["Daily_Return"]).cumprod()
    df["Cumulative_Strategy"] = (1 + df["Strategy_Return"]).cumprod()
    
    total_strategy_return = float(df["Cumulative_Strategy"].iloc[-1] - 1)
    total_market_return = float(df["Cumulative_Market"].iloc[-1] - 1)
    daily_strat = df["Strategy_Return"]
    sharpe = float((daily_strat.mean() / (daily_strat.std() + 1e-9)) * np.sqrt(252))
    
    rolling_max = df["Cumulative_Strategy"].cummax()
    drawdowns = (df["Cumulative_Strategy"] - rolling_max) / rolling_max
    max_drawdown = float(drawdowns.min())
    
    trades = df[df["Position"].diff() != 0]
    win_trades = (df["Strategy_Return"] > 0).sum()
    total_active_days = (df["Position"] > 0).sum()
    win_rate = float(win_trades / total_active_days) if total_active_days > 0 else 0.0
    
    metrics = {
        "strategy_name": "Dual_SMA_RSI_Momentum_v1",
        "benchmark": "Buy_and_Hold",
        "sample_period_days": n_days,
        "initial_capital_usd": 100000.0,
        "final_capital_usd": round(100000.0 * (1 + total_strategy_return), 2),
        "total_strategy_return_pct": round(total_strategy_return * 100, 2),
        "total_benchmark_return_pct": round(total_market_return * 100, 2),
        "annualized_sharpe_ratio": round(sharpe, 2),
        "max_drawdown_pct": round(max_drawdown * 100, 2),
        "win_rate_pct": round(win_rate * 100, 2),
        "fast_sma_window": 20,
        "slow_sma_window": 50,
        "rsi_filter_threshold": 50.0
    }
    
    metrics_path = os.path.join(output_dir, "strategy_metrics.json")
    with open(metrics_path, "w", encoding="utf-8") as f:
        json.dump(metrics, f, indent=2, ensure_ascii=False)
    print(f"[2/3] Generated Metrics JSON: {metrics_path}")
    
    # Generate TradingView Pine Script v5
    pine_code = '''//@version=5
strategy("Dual SMA + RSI Trend Momentum [Engineering Toolkit]", overlay=true, initial_capital=100000, default_qty_type=strategy.percent_of_equity, default_qty_value=100)

// Inputs
fastLen = input.int(20, "Fast SMA Period", minval=1)
slowLen = input.int(50, "Slow SMA Period", minval=1)
rsiLen  = input.int(14, "RSI Length", minval=1)
rsiThresh = input.float(50.0, "RSI Bullish Filter", minval=0.0, maxval=100.0)

// Indicators
fastSMA = ta.sma(close, fastLen)
slowSMA = ta.sma(close, slowLen)
rsiVal  = ta.rsi(close, rsiLen)

// Plots
plot(fastSMA, color=color.blue, title="SMA 20", linewidth=2)
plot(slowSMA, color=color.orange, title="SMA 50", linewidth=2)

// Conditions
bullishTrend = fastSMA > slowSMA
longCondition = bullishTrend and (rsiVal > rsiThresh)
exitCondition = fastSMA < slowSMA

// Orders
if (longCondition and strategy.position_size == 0)
    strategy.entry("Long Entry", strategy.long)

if (exitCondition and strategy.position_size > 0)
    strategy.close("Long Entry", comment="Trend Reversal Exit")
'''
    pine_path = os.path.join(output_dir, "tradingview_strategy.pine")
    with open(pine_path, "w", encoding="utf-8") as f:
        f.write(pine_code)
    print(f"[3/3] Generated Pine Script: {pine_path}")

if __name__ == "__main__":
    generate_ohlcv_and_backtest()
