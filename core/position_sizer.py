"""
APEX PREDATOR - Position Sizer
Intelligent position sizing with multiple strategies
"""

import numpy as np
from typing import Dict, Optional


class PositionSizer:
    """
    Calculate optimal position sizes using various methods
    """
    
    def __init__(self):
        self.name = "Position Sizer"
        
    def fixed_fractional(self, balance: float, risk_fraction: float,
                        stop_loss_pips: float, pip_value: float) -> float:
        """
        Fixed fractional position sizing
        
        Args:
            balance: Account balance
            risk_fraction: Fraction of balance to risk (e.g., 0.01 for 1%)
            stop_loss_pips: Stop loss distance in pips
            pip_value: Value per pip per lot
            
        Returns:
            Position size in lots
        """
        risk_amount = balance * risk_fraction
        
        if stop_loss_pips <= 0:
            return 0.0
        
        lot_size = risk_amount / (stop_loss_pips * pip_value)
        
        return self._normalize_lot_size(lot_size)
    
    def kelly_sizing(self, balance: float, win_rate: float,
                    win_loss_ratio: float, kelly_fraction: float = 0.25) -> float:
        """
        Position sizing based on Kelly Criterion
        
        Args:
            balance: Account balance
            win_rate: Historical win rate (0-1)
            win_loss_ratio: Average win / Average loss
            kelly_fraction: Fraction of full Kelly to use
            
        Returns:
            Risk amount in currency
        """
        if win_loss_ratio <= 0:
            return balance * 0.01
        
        # Kelly formula
        kelly = win_rate - ((1 - win_rate) / win_loss_ratio)
        kelly = max(0, kelly)  # Ensure non-negative
        
        # Apply fractional Kelly
        adjusted_kelly = kelly * kelly_fraction
        
        # Cap at reasonable limits
        adjusted_kelly = min(adjusted_kelly, 0.05)  # Max 5%
        
        return balance * adjusted_kelly
    
    def volatility_based(self, balance: float, base_risk: float,
                        current_atr: float, avg_atr: float) -> float:
        """
        Adjust position size based on volatility
        
        Args:
            balance: Account balance
            base_risk: Base risk amount
            current_atr: Current ATR
            avg_atr: Average ATR
            
        Returns:
            Adjusted risk amount
        """
        if avg_atr <= 0:
            return base_risk
        
        # Volatility ratio
        vol_ratio = current_atr / avg_atr
        
        # Inverse relationship: higher volatility = smaller position
        if vol_ratio > 1.5:
            # High volatility
            adjustment = 0.5
        elif vol_ratio > 1.2:
            # Above average volatility
            adjustment = 0.75
        elif vol_ratio < 0.8:
            # Low volatility
            adjustment = 1.25
        else:
            # Normal volatility
            adjustment = 1.0
        
        adjusted_risk = base_risk * adjustment
        
        # Ensure within limits
        max_risk = balance * 0.02  # Maximum 2%
        return min(adjusted_risk, max_risk)
    
    def confidence_based(self, base_risk: float, confidence: float,
                        min_confidence: float = 75) -> float:
        """
        Adjust position size based on signal confidence
        
        Args:
            base_risk: Base risk amount
            confidence: Signal confidence (0-100)
            min_confidence: Minimum confidence threshold
            
        Returns:
            Adjusted risk amount
        """
        if confidence < min_confidence:
            return 0.0
        
        # Scale risk based on confidence above minimum
        confidence_factor = (confidence - min_confidence) / (100 - min_confidence)
        
        # Non-linear scaling (more aggressive at higher confidence)
        confidence_factor = confidence_factor ** 1.5
        
        adjusted_risk = base_risk * (0.5 + 0.5 * confidence_factor)
        
        return adjusted_risk
    
    def market_condition_adjustment(self, base_risk: float, 
                                   market_regime: str) -> float:
        """
        Adjust position size based on market conditions
        
        Args:
            base_risk: Base risk amount
            market_regime: 'trending', 'ranging', 'volatile', 'quiet'
            
        Returns:
            Adjusted risk amount
        """
        adjustments = {
            'trending': 1.2,      # Trend following works well
            'ranging': 0.9,       # Mean reversion environment
            'volatile': 0.7,      # Reduce risk in volatility
            'quiet': 1.0,         # Normal risk in quiet markets
        }
        
        factor = adjustments.get(market_regime, 1.0)
        return base_risk * factor
    
    def calculate_optimal_size(self, balance: float, symbol: str,
                              signal_confidence: float, stop_loss_pips: float,
                              current_atr: float, avg_atr: float,
                              win_rate: float = 0.6, win_loss_ratio: float = 2.0,
                              market_regime: str = 'normal') -> Dict:
        """
        Calculate optimal position size using multiple methods
        
        Returns:
            Dict with position sizing details
        """
        # Base risk from Kelly Criterion
        kelly_risk = self.kelly_sizing(balance, win_rate, win_loss_ratio)
        
        # Adjust for confidence
        confidence_adjusted = self.confidence_based(kelly_risk, signal_confidence)
        
        # Adjust for volatility
        volatility_adjusted = self.volatility_based(
            balance, confidence_adjusted, current_atr, avg_atr
        )
        
        # Adjust for market conditions
        final_risk = self.market_condition_adjustment(
            volatility_adjusted, market_regime
        )
        
        # Calculate lot size
        pip_value = self._get_pip_value(symbol)
        
        if stop_loss_pips > 0:
            lot_size = final_risk / (stop_loss_pips * pip_value)
            lot_size = self._normalize_lot_size(lot_size)
        else:
            lot_size = 0.0
        
        return {
            'lot_size': lot_size,
            'risk_amount': final_risk,
            'risk_percentage': (final_risk / balance) * 100,
            'kelly_risk': kelly_risk,
            'confidence_adjustment': confidence_adjusted / kelly_risk if kelly_risk > 0 else 1.0,
            'volatility_adjustment': volatility_adjusted / confidence_adjusted if confidence_adjusted > 0 else 1.0,
            'final_adjustment': final_risk / volatility_adjusted if volatility_adjusted > 0 else 1.0,
        }
    
    def _get_pip_value(self, symbol: str) -> float:
        """Get pip value for symbol (per standard lot)"""
        # Simplified pip values for major pairs
        pip_values = {
            'EURUSD': 10,
            'GBPUSD': 10,
            'AUDUSD': 10,
            'NZDUSD': 10,
            'USDCHF': 10,
            'USDCAD': 10,
            'USDJPY': 9.09,  # Approximate
        }
        
        symbol_base = symbol[:6]
        return pip_values.get(symbol_base, 10)
    
    def _normalize_lot_size(self, lot_size: float, 
                           min_lot: float = 0.01,
                           max_lot: float = 10.0,
                           step: float = 0.01) -> float:
        """Normalize lot size to broker requirements"""
        # Round to step
        lot_size = round(lot_size / step) * step
        
        # Apply limits
        lot_size = max(min_lot, min(lot_size, max_lot))
        
        return round(lot_size, 2)


if __name__ == "__main__":
    print("📏 Testing Position Sizer...")
    
    sizer = PositionSizer()
    
    # Test parameters
    balance = 100000
    confidence = 85
    stop_loss = 20  # pips
    current_atr = 0.0015
    avg_atr = 0.0012
    
    # Calculate optimal size
    result = sizer.calculate_optimal_size(
        balance=balance,
        symbol='EURUSD',
        signal_confidence=confidence,
        stop_loss_pips=stop_loss,
        current_atr=current_atr,
        avg_atr=avg_atr,
        win_rate=0.65,
        win_loss_ratio=2.0,
        market_regime='trending'
    )
    
    print(f"\n📊 Position Sizing Results:")
    print(f"Lot Size: {result['lot_size']:.2f}")
    print(f"Risk Amount: ${result['risk_amount']:.2f}")
    print(f"Risk Percentage: {result['risk_percentage']:.2f}%")
    print(f"\nAdjustments:")
    print(f"  Kelly Risk: ${result['kelly_risk']:.2f}")
    print(f"  Confidence Factor: {result['confidence_adjustment']:.2f}x")
    print(f"  Volatility Factor: {result['volatility_adjustment']:.2f}x")
    print(f"  Market Regime Factor: {result['final_adjustment']:.2f}x")
    
    print(f"\n✅ Position Sizer test complete!")
