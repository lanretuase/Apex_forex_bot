"""
APEX PREDATOR - Risk Manager
Advanced risk management with Kelly Criterion and portfolio optimization
"""

import numpy as np
from typing import Dict, List, Optional
from datetime import datetime


class RiskManager:
    """
    Advanced risk management system
    """
    
    def __init__(self, config: Dict):
        self.config = config
        self.daily_loss_limit = config.get('daily_loss_limit', 5000)
        self.max_drawdown = config.get('max_drawdown', 10000)
        self.max_risk_per_trade = config.get('max_risk_per_trade', 0.01)
        self.max_concurrent_trades = config.get('max_concurrent_trades', 5)
        
        # Track daily performance
        self.daily_pnl = 0.0
        self.daily_trades = 0
        self.session_start_balance = 0.0
        self.max_equity = 0.0
        self.current_drawdown = 0.0
        
        # Position tracking
        self.open_positions = []
        
    def can_trade(self, current_balance: float, current_equity: float) -> Tuple[bool, str]:
        """
        Check if trading is allowed based on risk limits
        
        Returns:
            Tuple of (allowed, reason)
        """
        # Check daily loss limit
        if self.daily_pnl < -self.daily_loss_limit:
            return False, f"Daily loss limit reached: ${abs(self.daily_pnl):.2f}"
        
        # Check maximum drawdown
        if self.current_drawdown > self.max_drawdown:
            return False, f"Maximum drawdown exceeded: ${self.current_drawdown:.2f}"
        
        # Check concurrent trades
        if len(self.open_positions) >= self.max_concurrent_trades:
            return False, f"Maximum concurrent trades reached: {len(self.open_positions)}"
        
        # Check if in conservative mode
        if abs(self.daily_pnl) > self.daily_loss_limit * 0.6:
            return True, "CONSERVATIVE_MODE"
        
        return True, "OK"
    
    def calculate_position_size(self, balance: float, risk_amount: float, 
                               stop_loss_pips: float, symbol: str,
                               point_value: float = 0.00001) -> float:
        """
        Calculate position size based on risk parameters
        
        Args:
            balance: Account balance
            risk_amount: Amount to risk (in currency)
            stop_loss_pips: Stop loss distance in pips
            symbol: Trading symbol
            point_value: Point value for symbol
            
        Returns:
            Lot size
        """
        if stop_loss_pips <= 0:
            return 0.0
        
        # Calculate lot size
        # Risk = Lots * Stop Loss Pips * Point Value * Contract Size
        contract_size = 100000  # Standard lot
        
        lot_size = risk_amount / (stop_loss_pips * point_value * contract_size)
        
        # Round to 2 decimal places
        lot_size = round(lot_size, 2)
        
        # Ensure minimum lot size
        lot_size = max(0.01, lot_size)
        
        # Cap at reasonable maximum
        lot_size = min(lot_size, 10.0)
        
        return lot_size
    
    def kelly_criterion(self, win_rate: float, avg_win: float, avg_loss: float) -> float:
        """
        Calculate optimal position size using Kelly Criterion
        
        Args:
            win_rate: Historical win rate (0-1)
            avg_win: Average winning trade
            avg_loss: Average losing trade
            
        Returns:
            Optimal fraction of capital to risk (0-1)
        """
        if avg_loss == 0 or win_rate <= 0 or win_rate >= 1:
            return 0.01  # Default 1%
        
        # Kelly formula: K = W - (1-W) / R
        # W = win rate, R = win/loss ratio
        win_loss_ratio = avg_win / abs(avg_loss)
        kelly = win_rate - ((1 - win_rate) / win_loss_ratio)
        
        # Apply fractional Kelly (25% of full Kelly for safety)
        kelly_fraction = 0.25
        adjusted_kelly = kelly * kelly_fraction
        
        # Cap between 0.5% and 2%
        adjusted_kelly = max(0.005, min(adjusted_kelly, 0.02))
        
        return adjusted_kelly
    
    def calculate_optimal_risk(self, balance: float, confidence: float,
                              win_rate: float, avg_win: float, avg_loss: float) -> float:
        """
        Calculate optimal risk amount for trade
        
        Args:
            balance: Current balance
            confidence: Signal confidence (0-100)
            win_rate: Historical win rate
            avg_win: Average winning trade
            avg_loss: Average losing trade
            
        Returns:
            Risk amount in currency
        """
        # Base risk from Kelly Criterion
        kelly_fraction = self.kelly_criterion(win_rate, avg_win, avg_loss)
        
        # Adjust based on confidence
        confidence_multiplier = confidence / 100
        
        # Calculate risk amount
        risk_fraction = kelly_fraction * confidence_multiplier
        
        # Apply maximum risk limit
        risk_fraction = min(risk_fraction, self.max_risk_per_trade)
        
        risk_amount = balance * risk_fraction
        
        return risk_amount
    
    def validate_trade(self, symbol: str, direction: str, confidence: float,
                      balance: float, open_positions: List) -> Dict:
        """
        Validate if trade should be executed
        
        Returns:
            Dict with validation result
        """
        self.open_positions = open_positions
        
        # Check if trading allowed
        can_trade, reason = self.can_trade(balance, balance)
        
        if not can_trade and reason != "CONSERVATIVE_MODE":
            return {
                'approved': False,
                'reason': reason,
                'conservative_mode': False,
            }
        
        # Check for conflicting positions
        for pos in open_positions:
            if pos['symbol'] == symbol:
                if pos['type'] != direction:
                    return {
                        'approved': False,
                        'reason': f"Conflicting position exists for {symbol}",
                        'conservative_mode': False,
                    }
        
        # Check correlation with existing positions
        correlation_risk = self._check_correlation_risk(symbol, direction, open_positions)
        if correlation_risk > 0.8:
            return {
                'approved': False,
                'reason': f"High correlation with existing positions ({correlation_risk:.1%})",
                'conservative_mode': False,
            }
        
        conservative_mode = (reason == "CONSERVATIVE_MODE")
        
        return {
            'approved': True,
            'reason': 'Trade validated',
            'conservative_mode': conservative_mode,
        }
    
    def _check_correlation_risk(self, symbol: str, direction: str, 
                               open_positions: List) -> float:
        """Check correlation risk with existing positions"""
        if not open_positions:
            return 0.0
        
        # Simplified correlation check
        # In production, use actual correlation matrix
        correlated_pairs = {
            'EURUSD': ['GBPUSD', 'AUDUSD', 'NZDUSD'],
            'GBPUSD': ['EURUSD', 'AUDUSD', 'NZDUSD'],
            'USDJPY': ['USDCHF', 'USDCAD'],
            'GOLD': ['SILVER'],
        }
        
        same_direction_count = 0
        total_correlated = 0
        
        for pos in open_positions:
            pos_base = pos['symbol'][:6]
            symbol_base = symbol[:6]
            
            # Check if correlated
            if symbol_base in correlated_pairs.get(pos_base, []):
                total_correlated += 1
                if pos['type'] == direction:
                    same_direction_count += 1
        
        if total_correlated == 0:
            return 0.0
        
        return same_direction_count / total_correlated
    
    def update_daily_pnl(self, profit: float):
        """Update daily P&L"""
        self.daily_pnl += profit
        self.daily_trades += 1
    
    def update_drawdown(self, current_equity: float):
        """Update current drawdown"""
        if current_equity > self.max_equity:
            self.max_equity = current_equity
        
        self.current_drawdown = self.max_equity - current_equity
    
    def reset_daily_stats(self, starting_balance: float):
        """Reset daily statistics"""
        self.daily_pnl = 0.0
        self.daily_trades = 0
        self.session_start_balance = starting_balance
        self.max_equity = starting_balance
        print(f"📊 Daily stats reset. Starting balance: ${starting_balance:.2f}")
    
    def get_risk_report(self) -> Dict:
        """Generate risk management report"""
        return {
            'daily_pnl': self.daily_pnl,
            'daily_trades': self.daily_trades,
            'current_drawdown': self.current_drawdown,
            'max_equity': self.max_equity,
            'daily_loss_limit': self.daily_loss_limit,
            'daily_loss_used': abs(self.daily_pnl) / self.daily_loss_limit * 100,
            'open_positions': len(self.open_positions),
            'max_concurrent': self.max_concurrent_trades,
        }


if __name__ == "__main__":
    print("🛡️ Testing Risk Manager...")
    
    config = {
        'daily_loss_limit': 5000,
        'max_drawdown': 10000,
        'max_risk_per_trade': 0.01,
        'max_concurrent_trades': 5,
    }
    
    risk_mgr = RiskManager(config)
    risk_mgr.reset_daily_stats(100000)
    
    # Test Kelly Criterion
    kelly = risk_mgr.kelly_criterion(0.65, 150, 100)
    print(f"\n📈 Kelly Criterion: {kelly:.2%}")
    
    # Test optimal risk
    optimal_risk = risk_mgr.calculate_optimal_risk(100000, 85, 0.65, 150, 100)
    print(f"💰 Optimal Risk: ${optimal_risk:.2f}")
    
    # Test position sizing
    lot_size = risk_mgr.calculate_position_size(100000, optimal_risk, 20, 'EURUSD')
    print(f"📊 Position Size: {lot_size:.2f} lots")
    
    # Test trade validation
    validation = risk_mgr.validate_trade('EURUSD', 'BUY', 85, 100000, [])
    print(f"\n✅ Trade Validation: {validation}")
    
    # Test risk report
    report = risk_mgr.get_risk_report()
    print(f"\n📋 Risk Report:")
    for key, value in report.items():
        print(f"  {key}: {value}")
    
    print(f"\n✅ Risk Manager test complete!")
