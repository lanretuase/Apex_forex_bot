"""
APEX PREDATOR - Configuration Module
"""

from .prop_firm_config import (
    get_active_firm_config,
    get_active_risk_settings,
    validate_instrument,
    ACTIVE_FIRM
)

from .trading_config import (
    get_strategy_config,
    get_ml_config,
    get_risk_config,
    STRATEGY_WEIGHTS,
    SIGNAL_THRESHOLDS
)

from .mt5_config import (
    get_mt5_credentials,
    get_symbol_config,
    calculate_lot_size,
    ACTIVE_ACCOUNT
)

__all__ = [
    'get_active_firm_config',
    'get_active_risk_settings',
    'validate_instrument',
    'get_strategy_config',
    'get_ml_config',
    'get_risk_config',
    'get_mt5_credentials',
    'get_symbol_config',
    'calculate_lot_size',
    'ACTIVE_FIRM',
    'ACTIVE_ACCOUNT',
    'STRATEGY_WEIGHTS',
    'SIGNAL_THRESHOLDS',
]
