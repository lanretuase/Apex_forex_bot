"""
APEX PREDATOR - Statistical Arbitrage Engine
Pairs trading and mean reversion strategies with cointegration analysis
"""

import numpy as np
import pandas as pd
from typing import Dict, List, Tuple


class StatisticalArbitrageEngine:
    """
    Statistical arbitrage with pairs trading and mean reversion
    """
    
    def __init__(self):
        self.name = "Statistical Arbitrage Engine"
        self.version = "2.0"
        self.lookback_period = 100
        self.zscore_threshold = 2.0
        
        # Currency pair correlations
        self.major_pairs = {
            'EURUSD': ['GBPUSD', 'USDCHF'],
            'GBPUSD': ['EURUSD', 'GBPJPY'],
            'USDJPY': ['EURJPY', 'GBPJPY'],
        }
        
    def analyze_market(self, data: Dict[str, pd.DataFrame]) -> Dict:
        """
        Analyze market for statistical arbitrage opportunities
        
        Args:
            data: Dict of DataFrames for different currency pairs
            
        Returns:
            Dict with arbitrage signals and analysis
        """
        try:
            opportunities = []
            
            # Analyze each pair for mean reversion
            for symbol, df in data.items():
                mean_reversion = self._analyze_mean_reversion(df, symbol)
                if mean_reversion['signal'] != 'NEUTRAL':
                    opportunities.append(mean_reversion)
            
            # Analyze pairs for cointegration
            if len(data) >= 2:
                pairs_opportunities = self._analyze_pairs_trading(data)
                opportunities.extend(pairs_opportunities)
            
            # Rank opportunities by strength
            if opportunities:
                best_opportunity = max(opportunities, key=lambda x: x['confidence'])
                return best_opportunity
            else:
                return self._get_neutral_signal()
                
        except Exception as e:
            print(f"⚠️ Statistical arbitrage error: {e}")
            return self._get_neutral_signal()
    
    def _analyze_mean_reversion(self, data: pd.DataFrame, symbol: str) -> Dict:
        """Analyze single instrument for mean reversion"""
        if len(data) < self.lookback_period:
            return {'signal': 'NEUTRAL', 'confidence': 0.0}
        
        close_prices = data['close'].values[-self.lookback_period:]
        
        # Calculate z-score
        mean = np.mean(close_prices)
        std = np.std(close_prices)
        current_price = close_prices[-1]
        
        if std == 0:
            return {'signal': 'NEUTRAL', 'confidence': 0.0}
        
        zscore = (current_price - mean) / std
        
        # Check for mean reversion opportunity
        signal = 'NEUTRAL'
        confidence = 0.0
        
        if zscore > self.zscore_threshold:
            signal = 'SELL'  # Price too high, expect reversion
            confidence = min(abs(zscore) / 4 * 100, 100)
        elif zscore < -self.zscore_threshold:
            signal = 'BUY'  # Price too low, expect reversion
            confidence = min(abs(zscore) / 4 * 100, 100)
        
        # Calculate additional metrics
        volatility = self._calculate_volatility(close_prices)
        trend_strength = self._calculate_trend_strength(close_prices)
        
        return {
            'signal': signal,
            'confidence': confidence,
            'symbol': symbol,
            'strategy': 'mean_reversion',
            'zscore': float(zscore),
            'mean': float(mean),
            'std': float(std),
            'volatility': float(volatility),
            'trend_strength': float(trend_strength),
            'entry_price': float(current_price),
            'target_price': float(mean),
        }
    
    def _analyze_pairs_trading(self, data: Dict[str, pd.DataFrame]) -> List[Dict]:
        """Analyze pairs for cointegration trading"""
        opportunities = []
        symbols = list(data.keys())
        
        # Check all pairs
        for i in range(len(symbols)):
            for j in range(i + 1, len(symbols)):
                symbol1, symbol2 = symbols[i], symbols[j]
                
                # Get data
                df1 = data[symbol1]
                df2 = data[symbol2]
                
                # Ensure same length
                min_len = min(len(df1), len(df2))
                if min_len < self.lookback_period:
                    continue
                
                prices1 = df1['close'].values[-min_len:]
                prices2 = df2['close'].values[-min_len:]
                
                # Calculate spread
                spread_analysis = self._analyze_spread(prices1, prices2, 
                                                      symbol1, symbol2)
                
                if spread_analysis['signal'] != 'NEUTRAL':
                    opportunities.append(spread_analysis)
        
        return opportunities
    
    def _analyze_spread(self, prices1: np.ndarray, prices2: np.ndarray,
                       symbol1: str, symbol2: str) -> Dict:
        """Analyze spread between two instruments"""
        # Calculate hedge ratio (beta)
        returns1 = np.diff(prices1) / prices1[:-1]
        returns2 = np.diff(prices2) / prices2[:-1]
        
        covariance = np.cov(returns1, returns2)[0, 1]
        variance2 = np.var(returns2)
        
        if variance2 == 0:
            return {'signal': 'NEUTRAL', 'confidence': 0.0}
        
        hedge_ratio = covariance / variance2
        
        # Calculate spread
        spread = prices1 - hedge_ratio * prices2
        
        # Z-score of spread
        spread_mean = np.mean(spread)
        spread_std = np.std(spread)
        
        if spread_std == 0:
            return {'signal': 'NEUTRAL', 'confidence': 0.0}
        
        current_spread = spread[-1]
        zscore = (current_spread - spread_mean) / spread_std
        
        # Check for trading opportunity
        signal = 'NEUTRAL'
        confidence = 0.0
        action1 = 'HOLD'
        action2 = 'HOLD'
        
        if zscore > self.zscore_threshold:
            # Spread too high: sell symbol1, buy symbol2
            signal = 'PAIRS_TRADE'
            action1 = 'SELL'
            action2 = 'BUY'
            confidence = min(abs(zscore) / 4 * 100, 100)
        elif zscore < -self.zscore_threshold:
            # Spread too low: buy symbol1, sell symbol2
            signal = 'PAIRS_TRADE'
            action1 = 'BUY'
            action2 = 'SELL'
            confidence = min(abs(zscore) / 4 * 100, 100)
        
        # Calculate correlation
        correlation = np.corrcoef(returns1, returns2)[0, 1]
        
        return {
            'signal': signal,
            'confidence': confidence,
            'strategy': 'pairs_trading',
            'symbol1': symbol1,
            'symbol2': symbol2,
            'action1': action1,
            'action2': action2,
            'hedge_ratio': float(hedge_ratio),
            'spread_zscore': float(zscore),
            'correlation': float(correlation),
            'spread_mean': float(spread_mean),
            'spread_std': float(spread_std),
        }
    
    def _calculate_volatility(self, prices: np.ndarray) -> float:
        """Calculate price volatility"""
        returns = np.diff(prices) / prices[:-1]
        return np.std(returns) * np.sqrt(252)  # Annualized
    
    def _calculate_trend_strength(self, prices: np.ndarray) -> float:
        """Calculate trend strength"""
        # Linear regression slope
        x = np.arange(len(prices))
        slope = np.polyfit(x, prices, 1)[0]
        
        # Normalize by price level
        trend_strength = abs(slope) / np.mean(prices)
        
        return min(trend_strength * 100, 1.0)
    
    def _get_neutral_signal(self) -> Dict:
        """Return neutral signal"""
        return {
            'signal': 'NEUTRAL',
            'confidence': 0.0,
            'strategy': 'none',
        }


if __name__ == "__main__":
    print("📊 Testing Statistical Arbitrage Engine...")
    
    # Generate sample data
    np.random.seed(42)
    dates = pd.date_range('2024-01-01', periods=200, freq='H')
    
    data = {
        'EURUSD': pd.DataFrame({
            'close': 1.1000 + np.cumsum(np.random.randn(200) * 0.0001),
            'timestamp': dates
        }),
        'GBPUSD': pd.DataFrame({
            'close': 1.2500 + np.cumsum(np.random.randn(200) * 0.0001),
            'timestamp': dates
        }),
    }
    
    engine = StatisticalArbitrageEngine()
    result = engine.analyze_market(data)
    
    print(f"\n📈 Statistical Arbitrage Analysis:")
    print(f"Signal: {result['signal']}")
    print(f"Confidence: {result['confidence']:.1f}%")
    print(f"Strategy: {result.get('strategy', 'N/A')}")
    
    if result.get('strategy') == 'pairs_trading':
        print(f"\nPairs Trade:")
        print(f"  {result['symbol1']}: {result['action1']}")
        print(f"  {result['symbol2']}: {result['action2']}")
        print(f"  Hedge Ratio: {result['hedge_ratio']:.4f}")
        print(f"  Correlation: {result['correlation']:.3f}")
    
    print(f"\n✅ Statistical Arbitrage Engine test complete!")
