"""
APEX PREDATOR - Trading Configuration
Core trading parameters and strategy settings
"""

# Trading Strategy Parameters
STRATEGY_WEIGHTS = {
    'quantum_signals': 0.25,        # Quantum signal processor
    'rl_agents': 0.25,              # Multi-agent RL system
    'transformer': 0.20,            # Transformer engine
    'statistical_arb': 0.15,        # Statistical arbitrage
    'sentiment': 0.10,              # Sentiment analysis
    'microstructure': 0.05,         # Market microstructure
}

# Signal Confidence Thresholds
SIGNAL_THRESHOLDS = {
    'min_confidence': 0.75,         # Minimum 75% confidence
    'high_confidence': 0.85,        # High confidence threshold
    'ultra_confidence': 0.95,       # Ultra high confidence
}

# Position Management
POSITION_SETTINGS = {
    'max_positions': 10,            # Maximum concurrent positions
    'max_correlation': 0.7,         # Max correlation between positions
    'hedging_enabled': True,        # Allow hedging positions
    'partial_close_enabled': True,  # Enable partial position closing
}

# Timeframe Analysis
TIMEFRAMES = {
    'primary': 'H1',                # Primary trading timeframe (1 hour)
    'secondary': 'M15',             # Secondary timeframe (15 min)
    'confirmation': 'M5',           # Quick confirmation (5 min)
    'trend': 'H4',                  # Overall trend (4 hour)
}

# Technical Indicators
INDICATOR_PARAMS = {
    'rsi_period': 14,
    'rsi_overbought': 70,
    'rsi_oversold': 30,
    'macd_fast': 12,
    'macd_slow': 26,
    'macd_signal': 9,
    'ema_fast': 20,
    'ema_slow': 50,
    'ema_trend': 200,
    'atr_period': 14,
    'bb_period': 20,
    'bb_std': 2,
}

# Risk Management
RISK_PARAMS = {
    'kelly_fraction': 0.25,         # Use 25% of Kelly Criterion
    'max_risk_per_trade': 0.01,     # 1% max risk per trade
    'risk_reward_min': 2.0,         # Minimum 2:1 risk/reward
    'trailing_stop_activation': 1.5, # Activate trailing stop at 1.5R
    'trailing_stop_distance': 0.5,  # Trail at 0.5R distance
}

# Stop Loss & Take Profit
SL_TP_SETTINGS = {
    'use_atr_stops': True,          # Use ATR-based stops
    'atr_multiplier_sl': 2.0,       # Stop loss = 2 * ATR
    'atr_multiplier_tp': 4.0,       # Take profit = 4 * ATR
    'min_sl_pips': 10,              # Minimum stop loss in pips
    'max_sl_pips': 100,             # Maximum stop loss in pips
}

# Order Execution
EXECUTION_SETTINGS = {
    'slippage_tolerance': 3,        # Max 3 pips slippage
    'max_spread': 3,                # Max 3 pip spread
    'order_type': 'market',         # market or limit
    'retry_attempts': 3,            # Retry failed orders
    'retry_delay': 1,               # Seconds between retries
}

# Performance Optimization
OPTIMIZATION_PARAMS = {
    'min_trades_for_optimization': 100,
    'optimization_frequency': 'weekly',
    'performance_window': 30,       # Days for performance calculation
    'strategy_rebalance': True,     # Auto-rebalance strategy weights
}

# Machine Learning
ML_SETTINGS = {
    'retrain_frequency': 'daily',
    'min_training_samples': 1000,
    'validation_split': 0.2,
    'ensemble_models': ['xgboost', 'lightgbm', 'catboost'],
    'model_selection': 'voting',    # voting or stacking
}

# Sentiment Analysis
SENTIMENT_SOURCES = {
    'news_weight': 0.4,
    'social_weight': 0.3,
    'economic_calendar_weight': 0.3,
    'update_frequency': 300,        # Update every 5 minutes
}

# Performance Tracking
TRACKING_SETTINGS = {
    'calculate_metrics': ['sharpe', 'sortino', 'max_dd', 'win_rate', 'profit_factor'],
    'save_frequency': 'trade',      # Save after each trade
    'backup_frequency': 'daily',    # Daily backups
}

# Advanced Features
ADVANCED_FEATURES = {
    'use_quantum_analysis': True,
    'use_transformer_models': True,
    'use_rl_agents': True,
    'use_sentiment': True,
    'use_statistical_arb': True,
    'use_microstructure': True,
}

# Logging & Notifications
LOGGING_CONFIG = {
    'log_level': 'INFO',
    'log_to_file': True,
    'log_trades': True,
    'log_signals': True,
    'telegram_notifications': False,  # Set True and add bot token
    'telegram_bot_token': '',
    'telegram_chat_id': '',
}

# Data Management
DATA_SETTINGS = {
    'historical_bars': 500,         # Number of historical bars to fetch
    'update_frequency': 60,         # Update data every 60 seconds
    'cache_enabled': True,
    'cache_duration': 300,          # Cache for 5 minutes
}

def get_strategy_config():
    """Get complete strategy configuration"""
    return {
        'weights': STRATEGY_WEIGHTS,
        'thresholds': SIGNAL_THRESHOLDS,
        'positions': POSITION_SETTINGS,
        'timeframes': TIMEFRAMES,
        'indicators': INDICATOR_PARAMS,
        'risk': RISK_PARAMS,
        'sl_tp': SL_TP_SETTINGS,
        'execution': EXECUTION_SETTINGS,
    }

def get_ml_config():
    """Get machine learning configuration"""
    return ML_SETTINGS

def get_risk_config():
    """Get risk management configuration"""
    return {
        **RISK_PARAMS,
        **SL_TP_SETTINGS,
    }
