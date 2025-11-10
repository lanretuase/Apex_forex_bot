# 🚀 APEX PREDATOR - Deployment Guide

Complete step-by-step guide to deploy APEX PREDATOR for prop firm trading.

---

## 📋 Pre-Deployment Checklist

### ✅ Requirements
- [ ] Windows 10/11 with Python 3.8+
- [ ] MetaTrader 5 terminal installed
- [ ] MT5 demo/live account with API enabled
- [ ] Stable internet connection (24/7 for live trading)
- [ ] Minimum 8GB RAM, 4-core CPU recommended

### ✅ Accounts Needed
- [ ] MT5 broker account (FXTM, FTMO, etc.)
- [ ] Prop firm challenge account (if applicable)

---

## 📦 Step 1: Installation

### 1.1 Download Repository
```bash
# Clone or download APEX PREDATOR
cd C:\Users\YourName\Documents\
# Extract apex_forex_folder here
```

### 1.2 Install Python Dependencies
```bash
cd apex_forex_folder
pip install -r requirements.txt
```

### 1.3 Verify Installation
```bash
python -c "import MetaTrader5 as mt5; print('MT5 version:', mt5.__version__)"
```

Expected output: `MT5 version: 5.0.45` (or similar)

---

## ⚙️ Step 2: Configuration

### 2.1 Configure MT5 Credentials

Edit `config/mt5_config.py`:

```python
MT5_CREDENTIALS = {
    'FXTM': {
        'login': 67439856,           # Your MT5 login
        'password': 'YourPassword',   # Your MT5 password
        'server': 'FXTM-MT5',        # Your broker server
    }
}

ACTIVE_ACCOUNT = 'FXTM'  # Set your active account
```

### 2.2 Configure Prop Firm Settings

Edit `config/prop_firm_config.py`:

```python
ACTIVE_FIRM = 'FXTM'  # or 'FTMO', 'FUNDYOURFX', etc.

# Verify firm settings match your challenge
PROP_FIRM_CONFIGS = {
    'FXTM': {
        'initial_balance': 100000,      # Match your account
        'daily_loss_limit': 5000,       # Match firm rules
        'max_drawdown': 10000,          # Match firm rules
        'profit_target': 10000,         # Match firm target
    }
}
```

### 2.3 Configure Trading Parameters

Edit `config/trading_config.py`:

```python
# Strategy weights (must sum to 1.0)
STRATEGY_WEIGHTS = {
    'quantum': 0.25,        # Quantum analysis
    'rl_agents': 0.25,      # RL multi-agents
    'transformer': 0.20,    # Transformer
    'stat_arb': 0.15,       # Statistical arbitrage
    'sentiment': 0.10,      # Sentiment analysis
    'microstructure': 0.05, # Market microstructure
}

# Adjust confidence threshold
SIGNAL_THRESHOLDS = {
    'min_confidence': 0.75,  # 75% minimum (conservative)
}
```

---

## 🧪 Step 3: Testing

### 3.1 Test MT5 Connection

```bash
python core/mt5_connector.py
```

Expected output:
```
✅ Connected to MT5 account #67439856
Server: FXTM-MT5
Balance: $100,000.00
Equity: $100,000.00
```

### 3.2 Test Individual Strategies

```bash
# Test quantum processor
python strategies/quantum_signal_processor.py

# Test RL system
python strategies/multi_agent_rl_system.py

# Test transformer
python strategies/transformer_engine.py
```

Each should run without errors and show sample analysis.

### 3.3 Test Risk Manager

```bash
python core/risk_manager.py
```

Expected output:
```
Kelly Criterion: 0.81%
Optimal Risk: $810.00
Position Size: 0.41 lots
```

### 3.4 Full System Test (DRY RUN)

Before live trading, test the complete system:

```bash
# Edit main.py temporarily:
# Comment out actual order execution
# Add print statements instead

python main.py
```

Monitor for 15-30 minutes to ensure:
- Strategies generate signals
- Risk checks pass
- No errors or crashes

---

## 🎯 Step 4: Demo Trading

### 4.1 Enable Demo Mode

**CRITICAL**: Start with demo account!

```python
# In config/mt5_config.py
ACTIVE_ACCOUNT = 'FXTM'  # Ensure this is demo account
```

### 4.2 Launch System

```bash
python main.py
```

### 4.3 Monitor Performance

Watch for first 24-48 hours:
- Check console output for signals and trades
- Verify trades execute correctly in MT5
- Monitor P&L and drawdown
- Review performance reports

### 4.4 Demo Testing Period

Run demo for **minimum 1 week**:
- Day 1-2: System stability check
- Day 3-5: Performance validation
- Day 6-7: Risk management verification

**Proceed to live ONLY if:**
- ✅ No system crashes
- ✅ Win rate > 60%
- ✅ Max drawdown < 8%
- ✅ Daily loss limits respected

---

## 🚀 Step 5: Live Deployment

### 5.1 Switch to Live Account

**IMPORTANT**: Double-check everything!

```python
# config/mt5_config.py
MT5_CREDENTIALS = {
    'FXTM_LIVE': {
        'login': YOUR_LIVE_LOGIN,
        'password': 'YOUR_LIVE_PASSWORD',
        'server': 'FXTM-MT5',
    }
}

ACTIVE_ACCOUNT = 'FXTM_LIVE'
```

### 5.2 Conservative Start

For first week of live trading:

```python
# config/trading_config.py
SIGNAL_THRESHOLDS = {
    'min_confidence': 0.85,  # Higher threshold (more conservative)
}

# config/prop_firm_config.py
RISK_SETTINGS = {
    'max_risk_per_trade': 0.005,  # 0.5% instead of 1%
}
```

### 5.3 Launch Live System

```bash
# Final checklist before launch:
# [ ] Live credentials correct
# [ ] Conservative settings enabled
# [ ] MT5 terminal running
# [ ] Stable internet connection
# [ ] Monitoring plan in place

python main.py
```

### 5.4 First Day Monitoring

**CRITICAL**: Monitor closely!

- Check every 1-2 hours
- Verify each trade execution
- Monitor drawdown levels
- Be ready to stop if issues

---

## 📊 Step 6: Performance Monitoring

### 6.1 Daily Tasks

**Every Morning:**
```bash
# Review performance report
# System generates automatically
```

Check:
- Daily P&L
- Win rate
- Max drawdown
- Risk usage

**Every Evening:**
```bash
# Review open positions in MT5
# Check system logs for errors
```

### 6.2 Weekly Optimization

**Every Sunday:**
1. Review weekly performance metrics
2. Adjust strategy weights if needed
3. Update risk parameters
4. Check for system updates

### 6.3 Monthly Maintenance

**First of Month:**
1. Generate comprehensive report
2. Analyze strategy performance
3. Consider retraining ML models
4. Backup all data files

---

## 🛡️ Step 7: Risk Management

### 7.1 Emergency Stop Conditions

**STOP TRADING IMMEDIATELY IF:**
- Daily loss > 80% of limit
- Drawdown > 8%
- 5+ consecutive losses
- System errors/crashes
- Broker connection issues

### 7.2 Emergency Shutdown

```bash
# Press Ctrl+C in terminal
# System will gracefully shutdown
# Review shutdown report
```

### 7.3 Manual Override

If needed, close all positions manually in MT5:
1. Open MT5 terminal
2. Go to "Trade" tab
3. Right-click each position
4. Select "Close"

---

## 🔧 Step 8: Troubleshooting

### Common Issues

**1. MT5 Connection Failed**
```
Solution:
- Verify MT5 terminal is running
- Check login credentials
- Confirm internet connection
- Restart MT5 terminal
```

**2. No Signals Generated**
```
Solution:
- Check market hours (forex markets open?)
- Lower confidence threshold temporarily
- Verify data is being fetched
- Check for strategy errors in logs
```

**3. Orders Not Executing**
```
Solution:
- Verify account has sufficient margin
- Check if symbol trading is enabled
- Confirm lot size is valid
- Review MT5 order execution settings
```

**4. High CPU Usage**
```
Solution:
- Increase scan interval (60s → 120s)
- Reduce number of symbols
- Disable less important strategies
```

---

## 📈 Step 9: Optimization

### 9.1 Strategy Weight Tuning

After 1 month of live data:

```python
# Analyze which strategies perform best
# Increase weights for top performers
# Example:
STRATEGY_WEIGHTS = {
    'quantum': 0.30,      # Was best performer
    'transformer': 0.25,  # Second best
    'rl_agents': 0.20,    # Average
    'stat_arb': 0.15,     # Average
    'sentiment': 0.05,    # Underperformer
    'microstructure': 0.05,
}
```

### 9.2 Risk Parameter Adjustment

Based on performance:

```python
# If consistently profitable with low drawdown:
# Can gradually increase risk
RISK_SETTINGS = {
    'max_risk_per_trade': 0.012,  # 1.2% from 1%
}

# If approaching limits too often:
# Reduce risk
RISK_SETTINGS = {
    'max_risk_per_trade': 0.008,  # 0.8% from 1%
}
```

---

## 🎓 Step 10: Scaling Up

### 10.1 Pass Prop Firm Challenge

**Target Metrics:**
- 10% profit in 30 days
- Max drawdown < 8%
- Win rate > 65%
- Profit factor > 2.0

### 10.2 Multiple Accounts

Once proven on one account:
1. Replicate to second account
2. Use same configuration
3. Monitor both separately
4. Scale to 3-5 accounts max

### 10.3 Larger Account Sizes

After 3+ months success:
- Request funded account
- Increase from $100K to $200K+
- Maintain same risk percentages
- Double/triple absolute profits

---

## 📞 Support Resources

### Documentation
- `README.md`: System overview
- `config/`: Configuration examples
- Code comments: Throughout all files

### Logs
- Console output: Real-time monitoring
- `data/performance/`: Historical data
- MT5 logs: In MT5 terminal

### Community
- Prop firm forums: Strategy discussion
- MT5 documentation: Technical reference
- Python packages: Library help

---

## ⚠️ Final Warnings

### DO NOT:
- ❌ Start with live account
- ❌ Skip demo testing phase
- ❌ Ignore daily loss limits
- ❌ Override risk management
- ❌ Trade without monitoring

### DO:
- ✅ Test thoroughly on demo
- ✅ Start conservative
- ✅ Monitor daily performance
- ✅ Respect risk limits
- ✅ Keep detailed records

---

## 🎯 Success Roadmap

### Week 1-2: Setup & Testing
- Install and configure
- Demo testing
- System validation

### Week 3-4: Demo Trading
- Full demo deployment
- Performance tracking
- Risk verification

### Month 2: Conservative Live
- Switch to live
- Low risk settings
- Close monitoring

### Month 3+: Optimization
- Tune parameters
- Scale position sizes
- Maximize profits

### Month 6+: Scaling
- Multiple accounts
- Larger balances
- Sustained profitability

---

**🦅 Ready to dominate the prop firm challenges!**

*Remember: Discipline, patience, and proper risk management are keys to success.*

---

Last Updated: 2025-01-10
Version: 2.0
