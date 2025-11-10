"""
APEX PREDATOR - Market Microstructure Analyzer
Order flow, liquidity, and institutional activity detection
"""

import numpy as np
import pandas as pd
from typing import Dict, List


class MarketMicrostructureAnalyzer:
    """
    Analyze market microstructure for institutional activity and order flow
    """
    
    def __init__(self):
        self.name = "Market Microstructure Analyzer"
        self.version = "2.0"
        
    def analyze_market(self, data: pd.DataFrame) -> Dict:
        """
        Comprehensive microstructure analysis
        
        Args:
            data: DataFrame with OHLCV and tick data
            
        Returns:
            Dict with microstructure analysis
        """
        try:
            # Order flow analysis
            order_flow = self._analyze_order_flow(data)
            
            # Liquidity analysis
            liquidity = self._analyze_liquidity(data)
            
            # Smart money detection
            smart_money = self._detect_smart_money(data)
            
            # Volume profile analysis
            volume_profile = self._analyze_volume_profile(data)
            
            # Determine signal
            signal = self._generate_signal(order_flow, liquidity, 
                                          smart_money, volume_profile)
            
            return {
                **signal,
                'order_flow': order_flow,
                'liquidity': liquidity,
                'smart_money': smart_money,
                'volume_profile': volume_profile,
            }
            
        except Exception as e:
            print(f"⚠️ Microstructure analysis error: {e}")
            return self._get_neutral_signal()
    
    def _analyze_order_flow(self, data: pd.DataFrame) -> Dict:
        """Analyze order flow imbalance"""
        if len(data) < 20:
            return {'imbalance': 0.0, 'direction': 'neutral'}
        
        # Calculate buy/sell volume approximation
        close = data['close'].values
        volume = data['volume'].values if 'volume' in data.columns else np.ones(len(data))
        
        # Estimate aggressive buyers/sellers
        price_change = np.diff(close)
        
        buy_volume = []
        sell_volume = []
        
        for i in range(len(price_change)):
            if price_change[i] > 0:
                buy_volume.append(volume[i+1])
            elif price_change[i] < 0:
                sell_volume.append(volume[i+1])
        
        total_buy = sum(buy_volume)
        total_sell = sum(sell_volume)
        
        # Calculate imbalance
        if total_buy + total_sell > 0:
            imbalance = (total_buy - total_sell) / (total_buy + total_sell)
        else:
            imbalance = 0.0
        
        direction = 'bullish' if imbalance > 0 else 'bearish' if imbalance < 0 else 'neutral'
        
        return {
            'imbalance': float(imbalance),
            'direction': direction,
            'buy_volume': float(total_buy),
            'sell_volume': float(total_sell),
            'strength': float(abs(imbalance)),
        }
    
    def _analyze_liquidity(self, data: pd.DataFrame) -> Dict:
        """Analyze market liquidity"""
        if len(data) < 10:
            return {'level': 'unknown', 'score': 0.5}
        
        # Calculate spread proxy (high - low)
        high = data['high'].values if 'high' in data.columns else data['close'].values
        low = data['low'].values if 'low' in data.columns else data['close'].values
        spreads = high - low
        
        # Average spread
        avg_spread = np.mean(spreads)
        
        # Volume consistency
        volume = data['volume'].values if 'volume' in data.columns else np.ones(len(data))
        volume_cv = np.std(volume) / (np.mean(volume) + 1e-10)
        
        # Liquidity score (lower spread and consistent volume = high liquidity)
        spread_score = 1 / (1 + avg_spread * 10000)
        volume_score = 1 / (1 + volume_cv)
        
        liquidity_score = (spread_score + volume_score) / 2
        
        # Determine level
        if liquidity_score > 0.7:
            level = 'high'
        elif liquidity_score > 0.4:
            level = 'medium'
        else:
            level = 'low'
        
        return {
            'level': level,
            'score': float(liquidity_score),
            'avg_spread': float(avg_spread),
            'volume_consistency': float(1 - volume_cv),
        }
    
    def _detect_smart_money(self, data: pd.DataFrame) -> Dict:
        """Detect institutional/smart money activity"""
        if len(data) < 50:
            return {'detected': False, 'activity': 'none'}
        
        close = data['close'].values
        volume = data['volume'].values if 'volume' in data.columns else np.ones(len(data))
        
        # Calculate Money Flow Index approximation
        typical_price = close
        mf_positive = []
        mf_negative = []
        
        for i in range(1, len(typical_price)):
            mf = typical_price[i] * volume[i]
            if typical_price[i] > typical_price[i-1]:
                mf_positive.append(mf)
            else:
                mf_negative.append(mf)
        
        total_positive = sum(mf_positive)
        total_negative = sum(mf_negative)
        
        if total_positive + total_negative > 0:
            mfi = 100 * total_positive / (total_positive + total_negative)
        else:
            mfi = 50
        
        # Detect divergence (price vs volume)
        price_direction = np.sign(close[-1] - close[-20])
        volume_trend = np.polyfit(range(20), volume[-20:], 1)[0]
        
        divergence = (price_direction > 0 and volume_trend < 0) or \
                    (price_direction < 0 and volume_trend > 0)
        
        # Detect accumulation/distribution
        if mfi > 70:
            activity = 'accumulation'
            detected = True
        elif mfi < 30:
            activity = 'distribution'
            detected = True
        elif divergence:
            activity = 'divergence'
            detected = True
        else:
            activity = 'none'
            detected = False
        
        return {
            'detected': detected,
            'activity': activity,
            'mfi': float(mfi),
            'divergence': divergence,
        }
    
    def _analyze_volume_profile(self, data: pd.DataFrame) -> Dict:
        """Analyze volume profile and POC (Point of Control)"""
        if len(data) < 20:
            return {'poc': 0.0, 'value_area': (0.0, 0.0)}
        
        close = data['close'].values
        volume = data['volume'].values if 'volume' in data.columns else np.ones(len(data))
        
        # Create price bins
        price_range = np.max(close) - np.min(close)
        num_bins = min(20, len(data) // 2)
        bins = np.linspace(np.min(close), np.max(close), num_bins)
        
        # Calculate volume at each price level
        volume_profile = np.zeros(len(bins) - 1)
        
        for i in range(len(close)):
            bin_idx = np.digitize(close[i], bins) - 1
            if 0 <= bin_idx < len(volume_profile):
                volume_profile[bin_idx] += volume[i]
        
        # Find Point of Control (price with highest volume)
        poc_idx = np.argmax(volume_profile)
        poc = (bins[poc_idx] + bins[poc_idx + 1]) / 2
        
        # Calculate Value Area (70% of volume)
        total_volume = np.sum(volume_profile)
        target_volume = total_volume * 0.7
        
        # Expand from POC
        cumulative_volume = volume_profile[poc_idx]
        lower_idx = poc_idx
        upper_idx = poc_idx
        
        while cumulative_volume < target_volume and (lower_idx > 0 or upper_idx < len(volume_profile) - 1):
            if lower_idx > 0 and upper_idx < len(volume_profile) - 1:
                if volume_profile[lower_idx - 1] > volume_profile[upper_idx + 1]:
                    lower_idx -= 1
                    cumulative_volume += volume_profile[lower_idx]
                else:
                    upper_idx += 1
                    cumulative_volume += volume_profile[upper_idx]
            elif lower_idx > 0:
                lower_idx -= 1
                cumulative_volume += volume_profile[lower_idx]
            else:
                upper_idx += 1
                cumulative_volume += volume_profile[upper_idx]
        
        value_area_low = bins[lower_idx]
        value_area_high = bins[upper_idx + 1]
        
        return {
            'poc': float(poc),
            'value_area': (float(value_area_low), float(value_area_high)),
            'current_vs_poc': 'above' if close[-1] > poc else 'below',
            'in_value_area': value_area_low <= close[-1] <= value_area_high,
        }
    
    def _generate_signal(self, order_flow: Dict, liquidity: Dict,
                        smart_money: Dict, volume_profile: Dict) -> Dict:
        """Generate trading signal from microstructure analysis"""
        score = 0.0
        
        # Order flow contribution
        if order_flow['direction'] == 'bullish':
            score += order_flow['strength'] * 0.3
        elif order_flow['direction'] == 'bearish':
            score -= order_flow['strength'] * 0.3
        
        # Smart money contribution
        if smart_money['detected']:
            if smart_money['activity'] == 'accumulation':
                score += 0.25
            elif smart_money['activity'] == 'distribution':
                score -= 0.25
        
        # Volume profile contribution
        current_price_close = volume_profile.get('current_vs_poc')
        if current_price_close == 'above':
            score += 0.15
        elif current_price_close == 'below':
            score -= 0.15
        
        # Liquidity contribution (prefer high liquidity)
        liquidity_bonus = liquidity['score'] * 0.1
        
        # Determine signal
        total_score = score + liquidity_bonus
        
        if total_score > 0.3:
            signal = 'BUY'
        elif total_score < -0.3:
            signal = 'SELL'
        else:
            signal = 'NEUTRAL'
        
        confidence = min(abs(total_score) * 100, 100)
        
        return {
            'signal': signal,
            'confidence': float(confidence),
            'microstructure_score': float(total_score),
        }
    
    def _get_neutral_signal(self) -> Dict:
        """Return neutral signal"""
        return {
            'signal': 'NEUTRAL',
            'confidence': 0.0,
            'microstructure_score': 0.0,
            'order_flow': {},
            'liquidity': {},
            'smart_money': {},
            'volume_profile': {},
        }


if __name__ == "__main__":
    print("🔬 Testing Market Microstructure Analyzer...")
    
    # Generate sample data
    np.random.seed(42)
    dates = pd.date_range('2024-01-01', periods=100, freq='H')
    
    close = 1.1000 + np.cumsum(np.random.randn(100) * 0.0001)
    high = close + np.random.uniform(0.00005, 0.0002, 100)
    low = close - np.random.uniform(0.00005, 0.0002, 100)
    volume = np.random.randint(100, 1000, 100)
    
    data = pd.DataFrame({
        'close': close,
        'high': high,
        'low': low,
        'volume': volume,
        'timestamp': dates
    })
    
    analyzer = MarketMicrostructureAnalyzer()
    result = analyzer.analyze_market(data)
    
    print(f"\n📊 Microstructure Analysis:")
    print(f"Signal: {result['signal']}")
    print(f"Confidence: {result['confidence']:.1f}%")
    print(f"Microstructure Score: {result['microstructure_score']:.2f}")
    
    if result['order_flow']:
        print(f"\nOrder Flow:")
        print(f"  Direction: {result['order_flow']['direction']}")
        print(f"  Imbalance: {result['order_flow']['imbalance']:.2f}")
    
    if result['smart_money']:
        print(f"\nSmart Money:")
        print(f"  Detected: {result['smart_money']['detected']}")
        print(f"  Activity: {result['smart_money']['activity']}")
    
    print(f"\n✅ Market Microstructure Analyzer test complete!")
