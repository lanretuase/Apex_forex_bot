"""
APEX PREDATOR - MetaTrader 5 Configuration
MT5 connection and account settings
"""

# MT5 Account Credentials (FXTM Demo)
MT5_CREDENTIALS = {
    'FXTM': {
        'login': 67439856,
        'password': 'Project@@2025',
        'server': 'FXTM-MT5',
        'timeout': 60000,
        'portable': False,
    },
    'FTMO': {
        'login': 1511427759,
        'password': 'R$B4g9d?71$',
        'server': 'FTMO-Demo',
        'timeout': 60000,
        'portable': False,
    },
}

# Active Account
ACTIVE_ACCOUNT = 'FXTM'  # Change to switch accounts

# MT5 Connection Settings
CONNECTION_SETTINGS = {
    'max_retries': 3,
    'retry_delay': 5,
    'ping_interval': 300,           # Ping every 5 minutes
    'auto_reconnect': True,
    'connection_timeout': 30,
}

# Symbol Settings
SYMBOL_CONFIG = {
    'EURUSD': {
        'point_value': 0.00001,
        'contract_size': 100000,
        'min_lot': 0.01,
        'max_lot': 100.0,
        'lot_step': 0.01,
    },
    'GBPUSD': {
        'point_value': 0.00001,
        'contract_size': 100000,
        'min_lot': 0.01,
        'max_lot': 100.0,
        'lot_step': 0.01,
    },
    'USDJPY': {
        'point_value': 0.001,
        'contract_size': 100000,
        'min_lot': 0.01,
        'max_lot': 100.0,
        'lot_step': 0.01,
    },
    'AUDUSD': {
        'point_value': 0.00001,
        'contract_size': 100000,
        'min_lot': 0.01,
        'max_lot': 100.0,
        'lot_step': 0.01,
    },
    'USDCHF': {
        'point_value': 0.00001,
        'contract_size': 100000,
        'min_lot': 0.01,
        'max_lot': 100.0,
        'lot_step': 0.01,
    },
    'USDCAD': {
        'point_value': 0.00001,
        'contract_size': 100000,
        'min_lot': 0.01,
        'max_lot': 100.0,
        'lot_step': 0.01,
    },
    'NZDUSD': {
        'point_value': 0.00001,
        'contract_size': 100000,
        'min_lot': 0.01,
        'max_lot': 100.0,
        'lot_step': 0.01,
    },
}

# Trading Permissions
TRADING_PERMISSIONS = {
    'allow_trading': True,
    'allow_auto_trading': True,
    'allow_dll_imports': False,
    'allow_external_experts': False,
}

# Data Request Settings
DATA_REQUEST = {
    'max_bars': 10000,
    'default_timeframe': 'H1',
    'available_timeframes': ['M1', 'M5', 'M15', 'M30', 'H1', 'H4', 'D1'],
}

# Order Management
ORDER_SETTINGS = {
    'magic_number': 12345678,       # Unique EA identifier
    'order_comment': 'APEX_PREDATOR',
    'order_deviation': 10,          # Max price deviation in points
    'order_filling': 'FOK',         # Fill or Kill
}

# Performance Settings
PERFORMANCE_CONFIG = {
    'enable_tick_data': False,      # Disable for performance
    'enable_book_data': False,      # Disable for performance
    'cache_symbols': True,
    'cache_duration': 3600,         # Cache for 1 hour
}

def get_mt5_credentials():
    """Get MT5 credentials for active account"""
    return MT5_CREDENTIALS.get(ACTIVE_ACCOUNT, MT5_CREDENTIALS['FXTM'])

def get_symbol_config(symbol):
    """Get configuration for specific symbol"""
    return SYMBOL_CONFIG.get(symbol, SYMBOL_CONFIG['EURUSD'])

def get_connection_settings():
    """Get MT5 connection settings"""
    return CONNECTION_SETTINGS

def get_order_settings():
    """Get order management settings"""
    return ORDER_SETTINGS

def calculate_lot_size(symbol, risk_amount, stop_loss_points):
    """
    Calculate lot size based on risk amount and stop loss
    
    Args:
        symbol: Trading symbol
        risk_amount: Amount to risk in account currency
        stop_loss_points: Stop loss distance in points
        
    Returns:
        float: Calculated lot size
    """
    config = get_symbol_config(symbol)
    point_value = config['point_value']
    contract_size = config['contract_size']
    
    # Calculate lot size
    lot_size = risk_amount / (stop_loss_points * point_value * contract_size)
    
    # Round to lot step
    lot_step = config['lot_step']
    lot_size = round(lot_size / lot_step) * lot_step
    
    # Ensure within min/max limits
    lot_size = max(config['min_lot'], min(lot_size, config['max_lot']))
    
    return lot_size

def get_point_value(symbol):
    """Get point value for symbol"""
    config = get_symbol_config(symbol)
    return config['point_value']

def validate_lot_size(symbol, lot_size):
    """Validate if lot size is acceptable"""
    config = get_symbol_config(symbol)
    
    if lot_size < config['min_lot']:
        return config['min_lot']
    if lot_size > config['max_lot']:
        return config['max_lot']
        
    # Round to lot step
    lot_step = config['lot_step']
    return round(lot_size / lot_step) * lot_step
