import marimo

__generated_with = "0.20.4"
app = marimo.App(width="medium")


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    # The script creates 252 trading days (1 year) of data
    - Random walk price movement with 2% daily volatility
    - Includes OHLCV (Open, High, Low, Close, Volume) data
    - Starts at $100 per share
    """)
    return


@app.cell
def _(mo):
    mo.md(f"""
    ## Overview

    This notebook implements a **Simple Moving Average (SMA) Crossover Strategy**, one of the most fundamental algorithmic trading strategies. The strategy uses two moving averages of different periods to generate buy and sell signals.

    ### Strategy Logic:
    - **Fast SMA** (shorter period): Reacts quickly to price changes
    - **Slow SMA** (longer period): Represents the overall trend
    - **Buy Signal**: When fast SMA crosses above slow SMA (bullish crossover)
    - **Sell Signal**: When fast SMA crosses below slow SMA (bearish crossover)

    This is a trend-following strategy that aims to capture momentum in the market.
    """)
    return


@app.cell
def _(mo):
    mo.md(f"""
    ### Required Libraries

    We'll use the following Python libraries:
    - **marimo**: For reactive notebook functionality
    - **numpy**: For numerical operations and random number generation
    - **pandas**: For data manipulation and time series handling
    - **matplotlib**: For data visualization
    """)
    return


@app.cell
def _(mo):
    mo.md(f"""
    ## Step 1: Generate Sample Market Data

    We create realistic synthetic price data for backtesting:

    ### Data Characteristics:
    - **Time Period**: 252 trading days (approximately 1 year)
    - **Starting Price**: $$100$$ per share
    - **Daily Volatility**: $$2\%$$ standard deviation
    - **Price Model**: Geometric random walk with noise
    - **OHLCV Data**: Open, High, Low, Close, and Volume for each day

    The random walk model simulates realistic market behavior where prices follow a stochastic process.
    """)
    return


@app.cell
def _(mo, sma_fast_period, sma_slow_period):
    mo.md(f"""
    ## Step 2: Calculate Technical Indicators

    We compute the Simple Moving Averages and generate trading signals:

    ### Indicator Parameters:
    - **Fast SMA Period**: {sma_fast_period} days
    - **Slow SMA Period**: {sma_slow_period} days

    ### Signal Generation:
    1. **Fast SMA > Slow SMA** → Bullish signal (1)
    2. **Fast SMA < Slow SMA** → Bearish signal (-1)
    3. **Crossover Detection**: We identify exact points where the SMAs cross

    The `position` column tracks changes in the signal, allowing us to detect crossovers:
    - **Buy Signal**: Fast SMA crosses from below to above Slow SMA (position = 2)
    - **Sell Signal**: Fast SMA crosses from above to below Slow SMA (position = -2)
    """)
    return


@app.cell
def _(initial_capital, mo):
    mo.md(f"""
    ## Step 3: Backtest Simulation

    We simulate trading the strategy with the following rules:

    ### Trading Rules:
    - **Initial Capital**: ${initial_capital:,}
    - **Position Sizing**: All-in strategy (invest all available capital)
    - **Buy**: When a buy signal is generated and we're not already holding shares
    - **Sell**: When a sell signal is generated and we're holding shares
    - **No Short Selling**: We only trade long positions

    ### Performance Metrics Calculated:
    - Final portfolio value
    - Total return percentage
    - Comparison with buy-and-hold strategy
    - Number of trades executed

    This simple backtest doesn't account for transaction costs, slippage, or other real-world frictions.
    """)
    return


@app.cell
def _(mo, sma_fast_period, sma_slow_period):
    mo.md(f"""
    ## Step 4: Strategy Visualization

    We create two charts to analyze the strategy performance:

    ### Chart 1: Price and Signals
    - **Close Price**: The actual stock price over time
    - **Fast SMA** (orange): {sma_fast_period}-day moving average
    - **Slow SMA** (red): {sma_slow_period}-day moving average
    - **Green Triangles** (▲): Buy signals
    - **Red Triangles** (▼): Sell signals

    ### Chart 2: Portfolio Performance
    - **Blue Line**: Strategy portfolio value over time
    - **Gray Dashed Line**: Initial capital baseline

    This visualization helps identify:
    - How well the strategy captures trends
    - The timing of entry and exit points
    - Overall profitability compared to the initial investment
    """)
    return


@app.cell
def _(mo):
    mo.md(f"""
    ## Analysis and Next Steps

    ### Key Observations:
    - The SMA crossover strategy is a **lagging indicator** - it reacts to price movements after they occur
    - Performance depends heavily on the chosen SMA periods and market conditions
    - In trending markets, the strategy can capture significant moves
    - In ranging/sideways markets, it may generate false signals

    ### Potential Improvements:
    1. **Risk Management**: Add stop-loss and take-profit levels
    2. **Position Sizing**: Use volatility-adjusted position sizing
    3. **Multiple Timeframes**: Analyze signals across different timeframes
    4. **Additional Filters**: Combine with other indicators (RSI, MACD, etc.)
    5. **Transaction Costs**: Include realistic trading costs in the backtest
    6. **Walk-Forward Analysis**: Optimize parameters on training data, test on out-of-sample data

    ### Disclaimer:
    This is a simplified educational example. Real trading strategies require:
    - Proper risk management
    - Extensive backtesting with out-of-sample data
    - Consideration of market impact and liquidity
    - Robust statistical validation
    """)
    return


@app.cell
def _():
    #Imports
    import marimo as mo
    import numpy as np
    import pandas as pd

    return mo, np, pd


@app.cell
def _(np, pd):
    # Generate sample price data
    np.random.seed(42)
    dates = pd.date_range(start='2023-01-01', periods=252, freq='D')

    # Create realistic price data using random walk
    returns = np.random.randn(252) * 0.02  # 2% daily volatility
    price = 100 * np.cumprod(1 + returns)
    price = price + np.random.randn(252) * 0.5  # Add some noise

    price_data = pd.DataFrame({
        'date': dates,
        'close': price,
        'open': price * (1 + np.random.randn(252) * 0.005),
        'high': price * (1 + np.abs(np.random.randn(252)) * 0.01),
        'low': price * (1 - np.abs(np.random.randn(252)) * 0.01),
        'volume': np.random.randint(100000, 1000000, 252)
    })
    price_data.set_index('date', inplace=True)

    price_data.head()
    return (price_data,)


@app.cell
def _(price_data):
    # Calculate SMA indicators
    sma_fast_period = 10
    sma_slow_period = 30

    price_data['sma_fast'] = price_data['close'].rolling(window=sma_fast_period).mean()
    price_data['sma_slow'] = price_data['close'].rolling(window=sma_slow_period).mean()

    # Generate signals: 1 = buy, -1 = sell, 0 = hold
    price_data['signal'] = 0
    price_data.loc[price_data['sma_fast'] > price_data['sma_slow'], 'signal'] = 1
    price_data.loc[price_data['sma_fast'] < price_data['sma_slow'], 'signal'] = -1

    # Detect crossovers (position changes)
    price_data['position'] = price_data['signal'].diff()
    price_data['buy_signal'] = (price_data['position'] == 2).astype(int)  # Fast crosses above slow
    price_data['sell_signal'] = (price_data['position'] == -2).astype(int)  # Fast crosses below slow

    price_data.tail(10)
    return sma_fast_period, sma_slow_period


@app.cell
def _(pd, price_data, sma_fast_period, sma_slow_period):
    # Simple backtest simulation
    initial_capital = 10000
    shares = 0
    capital = initial_capital
    portfolio_value = []

    for i, row in price_data.iterrows():
        if pd.isna(row['sma_fast']) or pd.isna(row['sma_slow']):
            portfolio_value.append(capital)
            continue
    
        # Buy signal
        if row['buy_signal'] == 1 and shares == 0:
            shares = capital // row['close']
            capital -= shares * row['close']
    
        # Sell signal
        elif row['sell_signal'] == 1 and shares > 0:
            capital += shares * row['close']
            shares = 0
    
        # Track portfolio value
        portfolio_value.append(capital + shares * row['close'])

    price_data['portfolio_value'] = portfolio_value

    # Calculate performance metrics
    final_value = price_data['portfolio_value'].dropna().iloc[-1]
    total_return = (final_value - initial_capital) / initial_capital * 100
    buy_hold_return = (price_data['close'].iloc[-1] - price_data['close'].iloc[sma_slow_period]) / price_data['close'].iloc[sma_slow_period] * 100

    # Number of trades
    num_trades = price_data['buy_signal'].sum() + price_data['sell_signal'].sum()

    print(f"=== SMA Strategy Backtest Results ===")
    print(f"Fast SMA Period: {sma_fast_period}")
    print(f"Slow SMA Period: {sma_slow_period}")
    print(f"Initial Capital: ${initial_capital:,.2f}")
    print(f"Final Portfolio Value: ${final_value:,.2f}")
    print(f"Total Return: {total_return:.2f}%")
    print(f"Buy & Hold Return: {buy_hold_return:.2f}%")
    print(f"Number of Trades: {num_trades}")
    return (initial_capital,)


@app.cell
def _(initial_capital, price_data, sma_fast_period, sma_slow_period):
    # Visualize the strategy
    import matplotlib.pyplot as plt

    fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(12, 8), sharex=True)

    # Price and SMA chart
    ax1.plot(price_data.index, price_data['close'], label='Close Price', alpha=0.7)
    ax1.plot(price_data.index, price_data['sma_fast'], label=f'SMA {sma_fast_period}', color='orange')
    ax1.plot(price_data.index, price_data['sma_slow'], label=f'SMA {sma_slow_period}', color='red')

    # Mark buy and sell signals
    buy_signals = price_data[price_data['buy_signal'] == 1]
    sell_signals = price_data[price_data['sell_signal'] == 1]
    ax1.scatter(buy_signals.index, buy_signals['close'], marker='^', color='green', s=100, label='Buy Signal', zorder=5)
    ax1.scatter(sell_signals.index, sell_signals['close'], marker='v', color='red', s=100, label='Sell Signal', zorder=5)

    ax1.set_title('SMA Crossover Strategy - Price Chart')
    ax1.set_ylabel('Price ($)')
    ax1.legend(loc='upper left')
    ax1.grid(True, alpha=0.3)

    # Portfolio value chart
    ax2.plot(price_data.index, price_data['portfolio_value'], label='Strategy Portfolio Value', color='blue')
    ax2.axhline(y=initial_capital, color='gray', linestyle='--', label='Initial Capital')
    ax2.set_title('Portfolio Value Over Time')
    ax2.set_ylabel('Portfolio Value ($)')
    ax2.set_xlabel('Date')
    ax2.legend(loc='upper left')
    ax2.grid(True, alpha=0.3)

    plt.tight_layout()
    plt.gca()
    return


if __name__ == "__main__":
    app.run()
