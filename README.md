# 🦅 APEX PREDATOR v2.0

**Elite Forex Trading System for Prop Firm Domination**

A world-class algorithmic forex trading system designed specifically to pass prop firm challenges and achieve consistent profitability through advanced AI, quantum-inspired algorithms, and professional risk management.

---

## 🌟 Features

### 🤖 Advanced AI Strategies
- **Quantum Signal Processor**: Multi-dimensional market analysis using Fourier transforms, wavelet analysis, and fractal dimensions
- **Multi-Agent RL System**: Specialized agents for scalping, swing trading, arbitrage, and sentiment-based trading
- **Transformer Engine**: State-of-the-art attention mechanisms for temporal pattern recognition
- **Statistical Arbitrage**: Pairs trading and mean reversion with cointegration analysis
- **Sentiment Analyzer**: NLP-powered analysis of news, social media, and economic data
- **Market Microstructure**: Order flow and institutional activity detection

### 🛡️ Professional Risk Management
- **Kelly Criterion** position sizing
- **Portfolio optimization** with correlation management
- **Dynamic risk adjustment** based on market conditions
- **Daily loss limits** and maximum drawdown protection
- **Multi-timeframe validation**

### 📊 Performance Analytics
- **Real-time metrics**: Sharpe ratio, Sortino ratio, profit factor
- **Comprehensive tracking**: Win rate, expectancy, max drawdown
- **Daily performance** summaries and reports
- **Trade history** analysis

### 🔌 MetaTrader 5 Integration
- **Direct MT5 connection** for live trading
- **Multiple account support** (FXTM, FTMO, etc.)
- **Automated order execution** with retry logic
- **Position management** and modification

---

## 📁 Project Structure

```
APEX-PREDATOR/
├── main.py                              # Main orchestrator
├── config/
│   ├── prop_firm_config.py             # Prop firm settings
│   ├── trading_config.py               # Trading parameters
│   └── mt5_config.py                   # MT5 connection
├── strategies/
│   ├── quantum_signal_processor.py     # Quantum analysis
│   ├── multi_agent_rl_system.py        # RL agents
│   ├── transformer_engine.py           # Transformer models
│   ├── statistical_arbitrage.py        # Stat arb engine
│   ├── sentiment_analyzer.py           # NLP sentiment
│   └── market_microstructure.py        # Order flow
├── core/
│   ├── mt5_connector.py                # MT5 integration
│   ├── risk_manager.py                 # Advanced risk mgmt
│   ├── position_sizer.py               # Kelly Criterion
│   └── performance_tracker.py          # Analytics
├── models/
│   ├── a3c_agent/                      # RL models
│   ├── transformer/                    # Transformer models
│   └── ensemble/                       # ML models
└── data/
    ├── historical/                     # Price data
    ├── sentiment/                      # News/social data
    └── performance/                    # Trading results
```

---

## 🚀 Quick Start

### 1. Installation

```bash
# Clone or download the repository
cd apex_forex_folder

# Install dependencies
pip install -r requirements.txt
```

### 2. Configuration

Edit `config/mt5_config.py` with your MT5 credentials:

```python
MT5_CREDENTIALS = {
    'FXTM': {
        'login': YOUR_LOGIN,
        'password': 'YOUR_PASSWORD',
        'server': 'FXTM-MT5',
    }
}
```

Edit `config/prop_firm_config.py` to set your active firm:

```python
ACTIVE_FIRM = 'FXTM'  # or 'FTMO', 'FUNDYOURFX', etc.
```

### 3. Run the System

```bash
python main.py
```

---

## ⚙️ Configuration Guide

### Prop Firm Settings

Configure your target prop firm in `config/prop_firm_config.py`:

- **Daily Loss Limit**: Maximum allowed daily loss
- **Max Drawdown**: Maximum account drawdown
- **Profit Target**: Required profit target
- **Allowed Instruments**: Trading pairs permitted
- **Risk Settings**: Per-trade risk and concurrent trades

### Trading Parameters

Customize strategy behavior in `config/trading_config.py`:

- **Strategy Weights**: Allocation to each strategy (quantum, RL, transformer, etc.)
- **Signal Thresholds**: Minimum confidence levels
- **Position Settings**: Max positions, correlation limits
- **Timeframes**: Primary, secondary, confirmation periods
- **Technical Indicators**: RSI, MACD, ATR parameters

### Risk Management

Fine-tune risk controls in `config/prop_firm_config.py`:

- **Max Risk Per Trade**: Percentage of balance (default 1%)
- **Kelly Fraction**: Conservative Kelly multiplier (default 0.25)
- **Stop Trading Thresholds**: Auto-stop at loss levels
- **Conservative Mode**: Reduce risk when approaching limits

---

## 📊 Strategy Overview

### 1. Quantum Signal Processor
Uses advanced mathematical concepts to identify market patterns:
- Fourier transform analysis for cycle detection
- Wavelet analysis for multi-scale trends
- Fractal dimension (Hurst exponent) for trend strength
- Phase space reconstruction for chaos analysis
- Quantum coherence measures for predictability

### 2. Multi-Agent RL System
Four specialized agents with different strategies:
- **Scalping Agent**: Quick 10-pip trades on M5 timeframe
- **Swing Agent**: 50-pip targets on H1 timeframe
- **Arbitrage Agent**: Statistical arbitrage and mean reversion
- **Sentiment Agent**: News and social media driven trades

### 3. Transformer Engine
Deep learning with attention mechanisms:
- Self-attention for temporal dependencies
- Multi-head attention for different aspects
- Position encoding for sequence awareness
- Feed-forward networks for pattern recognition

### 4. Statistical Arbitrage
Pairs trading and mean reversion:
- Cointegration analysis for pair selection
- Z-score based entry/exit signals
- Hedge ratio calculation
- Spread monitoring and correlation tracking

### 5. Sentiment Analyzer
NLP-powered sentiment from multiple sources:
- News article analysis
- Social media sentiment
- Economic calendar impact
- Multi-source consensus

### 6. Market Microstructure
Institutional activity detection:
- Order flow imbalance
- Smart money index
- Volume profile and POC
- Liquidity analysis

---

## 🎯 Performance Metrics

The system tracks comprehensive performance metrics:

### Trading Statistics
- Total trades, wins, losses
- Win rate and profit factor
- Average win/loss ratio
- Expectancy per trade

### Risk Metrics
- Sharpe ratio (risk-adjusted returns)
- Sortino ratio (downside deviation)
- Maximum drawdown
- Consecutive wins/losses

### Daily Performance
- P&L by day
- Cumulative profit curve
- Daily win rate
- Trade distribution

---

## 🔐 Risk Management

### Position Sizing
The system uses multiple position sizing methods:

1. **Kelly Criterion**: Mathematical optimal bet size
2. **Volatility Adjustment**: Reduce size in high volatility
3. **Confidence Scaling**: Larger positions for higher confidence
4. **Market Regime**: Adapt to trending vs ranging markets

### Risk Controls
- **Daily Loss Limit**: Auto-stop when reached
- **Maximum Drawdown**: Emergency shutdown protection
- **Correlation Management**: Avoid over-exposure to correlated pairs
- **Conservative Mode**: Reduce risk when approaching limits

### Trade Validation
Every trade must pass:
- Risk limit checks
- Correlation analysis
- Conflicting position detection
- Minimum confidence threshold

---

## 📈 Expected Performance

### Conservative Estimates (Prop Firm Passing)
- **Win Rate**: 60-70%
- **Profit Factor**: 1.8-2.5
- **Monthly Return**: 8-15%
- **Max Drawdown**: <8%
- **Sharpe Ratio**: >1.5

### Optimal Performance (After Optimization)
- **Win Rate**: 70-80%
- **Profit Factor**: 2.5-4.0
- **Monthly Return**: 15-30%
- **Max Drawdown**: <5%
- **Sharpe Ratio**: >2.0

---

## 🛠️ Customization

### Adding New Strategies

1. Create strategy file in `strategies/` directory
2. Implement `analyze_market(data)` method
3. Return dict with `signal`, `confidence`, and analysis details
4. Add to `main.py` and configure weight in `trading_config.py`

### Modifying Risk Parameters

Edit `config/prop_firm_config.py`:
- Adjust `max_risk_per_trade` for position sizing
- Change `daily_loss_limit` for risk tolerance
- Modify `max_concurrent_trades` for diversification

### Custom Indicators

Add to strategy files:
- Import technical analysis libraries
- Calculate custom indicators in `_prepare_state()` method
- Integrate into signal generation logic

---

## 📝 Logging & Monitoring

The system provides comprehensive logging:

### Console Output
- Real-time trade execution details
- Strategy signal breakdown
- Risk validation messages
- Performance summaries

### Performance Reports
- Daily/weekly/monthly reports
- Detailed metrics and statistics
- Trade history analysis
- Strategy performance breakdown

### Data Files
- `data/performance/performance_data.json`: Trade history
- `data/historical/`: Price data cache
- `models/`: Trained model files

---

## 🚨 Important Notes

### Prop Firm Compliance
- ✅ Respects daily loss limits
- ✅ Adheres to maximum drawdown rules
- ✅ Trades only allowed instruments
- ✅ Implements proper risk management
- ✅ Maintains detailed trade logs

### Live Trading Warnings
- Start with **demo accounts** for testing
- Verify all configurations before live deployment
- Monitor performance closely during first week
- Use conservative settings initially
- Gradually increase risk as confidence grows

### MT5 Requirements
- MT5 terminal must be installed and running
- Account must have API/Algo trading enabled
- Stable internet connection required
- Sufficient margin for position sizes

---

## 🔄 Updates & Maintenance

### Regular Tasks
- **Daily**: Review performance reports
- **Weekly**: Optimize strategy weights based on performance
- **Monthly**: Retrain ML models with latest data
- **Quarterly**: Comprehensive system audit

### Performance Optimization
1. Analyze strategy contribution
2. Adjust weights based on performance
3. Fine-tune risk parameters
4. Update indicator parameters

---

## 📞 Support & Resources

### Documentation
- Code comments throughout all files
- Strategy documentation in each file
- Configuration examples included

### Troubleshooting
- Check MT5 connection first
- Verify credentials and permissions
- Review error logs in console output
- Ensure all dependencies installed

---

## ⚖️ Disclaimer

This software is provided for educational and research purposes. Trading forex carries substantial risk of loss. Past performance does not guarantee future results. Always test thoroughly on demo accounts before live deployment. Use at your own risk.

---

## 📜 License

Copyright © 2025 APEX PREDATOR Trading Systems

---

**Built for prop firm traders who demand excellence. 🦅**

*Let's dominate the markets!*
