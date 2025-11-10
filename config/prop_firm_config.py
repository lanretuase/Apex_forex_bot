"""
APEX PREDATOR - Prop Firm Configuration
Configure settings for different prop firm challenges
"""

# Prop Firm Settings
PROP_FIRM_SETTINGS = {
    'FXTM': {
        'account_type': 'demo',
        'initial_balance': 100000,
        'daily_loss_limit': 5000,  # 5% daily loss limit
        'max_drawdown': 10000,  # 10% max drawdown
        'profit_target': 10000,  # 10% profit target
        'max_daily_trades': 20,
        'allowed_instruments': ['EURUSD', 'GBPUSD', 'USDJPY', 'AUDUSD', 'USDCHF', 
                               'USDCAD', 'NZDUSD', 'GOLD', 'SILVER', 'OIL'],
    },
    'FTMO': {
        'account_type': 'demo',
        'initial_balance': 200000,
        'daily_loss_limit': 10000,  # 5% daily loss limit
        'max_drawdown': 20000,  # 10% max drawdown
        'profit_target': 20000,  # 10% profit target
        'max_daily_trades': 30,
        'allowed_instruments': ['EURUSD', 'GBPUSD', 'USDJPY', 'AUDUSD', 'USDCHF',
                               'USDCAD', 'NZDUSD', 'EURGBP', 'EURJPY', 'GBPJPY'],
    },
    'FUNDYOURFX': {
        'account_type': 'demo',
        'initial_balance': 3000000,
        'daily_loss_limit': 150000,  # 5% daily loss limit
        'max_drawdown': 300000,  # 10% max drawdown
        'profit_target': 300000,  # 10% profit target
        'max_daily_trades': 50,
        'allowed_instruments': ['EURUSD', 'GBPUSD', 'USDJPY', 'AUDUSD', 'USDCHF',
                               'USDCAD', 'NZDUSD', 'GOLD', 'SILVER'],
    }
}

# Current Active Firm
ACTIVE_FIRM = 'FXTM'  # Change to switch between prop firms

# Risk Management per Firm
FIRM_RISK_SETTINGS = {
    'FXTM': {
        'max_risk_per_trade': 0.01,  # 1% per trade
        'max_concurrent_trades': 5,
        'stop_trading_at_loss': 3000,  # Stop at 3% daily loss
        'conservative_mode_threshold': 2000,  # Switch to conservative at 2% loss
    },
    'FTMO': {
        'max_risk_per_trade': 0.01,  # 1% per trade
        'max_concurrent_trades': 7,
        'stop_trading_at_loss': 6000,  # Stop at 3% daily loss
        'conservative_mode_threshold': 4000,  # Switch to conservative at 2% loss
    },
    'FUNDYOURFX': {
        'max_risk_per_trade': 0.01,  # 1% per trade
        'max_concurrent_trades': 10,
        'stop_trading_at_loss': 90000,  # Stop at 3% daily loss
        'conservative_mode_threshold': 60000,  # Switch to conservative at 2% loss
    }
}

# Trading Hours (UTC)
TRADING_HOURS = {
    'start_hour': 7,  # 7 AM UTC (London open)
    'end_hour': 16,   # 4 PM UTC (NY session)
    'avoid_news_minutes_before': 30,
    'avoid_news_minutes_after': 30,
}

# Performance Targets
DAILY_TARGETS = {
    'min_profit': 500,  # Minimum daily profit to be satisfied
    'optimal_profit': 1500,  # Optimal daily profit
    'stop_at_profit': 3000,  # Stop trading when reached
}

def get_active_firm_config():
    """Get configuration for currently active firm"""
    return PROP_FIRM_SETTINGS.get(ACTIVE_FIRM, PROP_FIRM_SETTINGS['FXTM'])

def get_active_risk_settings():
    """Get risk settings for currently active firm"""
    return FIRM_RISK_SETTINGS.get(ACTIVE_FIRM, FIRM_RISK_SETTINGS['FXTM'])

def validate_instrument(instrument):
    """Check if instrument is allowed for active firm"""
    config = get_active_firm_config()
    return instrument in config['allowed_instruments']

def get_max_position_size(balance, instrument):
    """Calculate maximum position size based on risk settings"""
    risk_settings = get_active_risk_settings()
    max_risk = balance * risk_settings['max_risk_per_trade']
    return max_risk
