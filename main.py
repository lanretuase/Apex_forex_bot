"""
APEX PREDATOR - Main Trading Orchestrator
World-class forex trading system for prop firm domination
"""

import sys
import time
from datetime import datetime
from typing import Dict, List

# Add project root to path
sys.path.append('.')

# Import configurations
from config.prop_firm_config import get_active_firm_config, get_active_risk_settings
from config.trading_config import get_strategy_config, SIGNAL_THRESHOLDS
from config.mt5_config import get_mt5_credentials, get_connection_settings

# Import core systems
from core.mt5_connector import MT5Connector
from core.risk_manager import RiskManager
from core.position_sizer import PositionSizer
from core.performance_tracker import PerformanceTracker

# Import strategies
from strategies.quantum_signal_processor import QuantumSignalProcessor
from strategies.multi_agent_rl_system import MultiAgentSystem
from strategies.transformer_engine import TransformerEngine
from strategies.statistical_arbitrage import StatisticalArbitrageEngine
from strategies.sentiment_analyzer import SentimentAnalyzer
from strategies.market_microstructure import MarketMicrostructureAnalyzer


class APEXPredator:
    """
    Main trading system orchestrator
    """
    
    def __init__(self):
        print("=" * 70)
        print("🦅 APEX PREDATOR - Elite Forex Trading System")
        print("=" * 70)
        
        # Load configurations
        self.firm_config = get_active_firm_config()
        self.risk_settings = get_active_risk_settings()
        self.strategy_config = get_strategy_config()
        self.mt5_creds = get_mt5_credentials()
        
        print(f"\n📋 Active Firm: {self.firm_config}")
        print(f"💰 Account Balance: ${self.firm_config['initial_balance']:,.0f}")
        
        # Initialize core systems
        self.mt5 = None
        self.risk_manager = None
        self.position_sizer = None
        self.performance_tracker = None
        
        # Initialize strategy engines
        self.quantum_processor = QuantumSignalProcessor()
        self.rl_system = MultiAgentSystem()
        self.transformer = TransformerEngine()
        self.stat_arb = StatisticalArbitrageEngine()
        self.sentiment = SentimentAnalyzer()
        self.microstructure = MarketMicrostructureAnalyzer()
        
        # Trading state
        self.is_running = False
        self.last_trade_time = {}
        
    def initialize(self) -> bool:
        """Initialize all systems"""
        try:
            print("\n🔧 Initializing systems...")
            
            # Connect to MT5
            print("🔌 Connecting to MetaTrader 5...")
            self.mt5 = MT5Connector(
                login=self.mt5_creds['login'],
                password=self.mt5_creds['password'],
                server=self.mt5_creds['server']
            )
            
            if not self.mt5.connect():
                print("❌ Failed to connect to MT5")
                return False
            
            # Initialize risk manager
            print("🛡️ Initializing risk manager...")
            self.risk_manager = RiskManager(self.firm_config)
            
            account_info = self.mt5.get_account_info()
            self.risk_manager.reset_daily_stats(account_info['balance'])
            
            # Initialize position sizer
            print("📏 Initializing position sizer...")
            self.position_sizer = PositionSizer()
            
            # Initialize performance tracker
            print("📊 Initializing performance tracker...")
            self.performance_tracker = PerformanceTracker()
            
            print("✅ All systems initialized successfully!\n")
            return True
            
        except Exception as e:
            print(f"❌ Initialization error: {e}")
            return False
    
    def analyze_market(self, symbol: str) -> Dict:
        """
        Comprehensive market analysis using all strategies
        
        Args:
            symbol: Trading symbol
            
        Returns:
            Dict with composite analysis
        """
        try:
            # Get market data
            data = self.mt5.get_historical_data(symbol, 'H1', 500)
            
            if data.empty:
                return {'signal': 'NEUTRAL', 'confidence': 0}
            
            # Run all strategy engines
            print(f"\n🔍 Analyzing {symbol}...")
            
            # 1. Quantum Analysis
            quantum_result = self.quantum_processor.analyze_market(data)
            print(f"  🔬 Quantum: {quantum_result['signal']} ({quantum_result['confidence']:.1f}%)")
            
            # 2. Multi-Agent RL
            state = self._prepare_state(data)
            rl_result = self.rl_system.analyze_market(state)
            print(f"  🤖 RL Agents: {rl_result['signal']} ({rl_result['confidence']:.1f}%)")
            
            # 3. Transformer
            transformer_result = self.transformer.analyze_market(data)
            print(f"  🧠 Transformer: {transformer_result['signal']} ({transformer_result['confidence']:.1f}%)")
            
            # 4. Market Microstructure
            micro_result = self.microstructure.analyze_market(data)
            print(f"  🔬 Microstructure: {micro_result['signal']} ({micro_result['confidence']:.1f}%)")
            
            # Combine signals
            composite = self._combine_signals([
                (quantum_result, 0.25),
                (rl_result, 0.25),
                (transformer_result, 0.20),
                (micro_result, 0.30),
            ])
            
            print(f"\n  ⚡ COMPOSITE: {composite['signal']} ({composite['confidence']:.1f}%)")
            
            return composite
            
        except Exception as e:
            print(f"❌ Analysis error for {symbol}: {e}")
            return {'signal': 'NEUTRAL', 'confidence': 0}
    
    def _prepare_state(self, data: pd.DataFrame) -> Dict:
        """Prepare state dict for RL agents"""
        if len(data) < 50:
            return {}
        
        recent = data.tail(50)
        
        return {
            'close': recent['close'].iloc[-1],
            'rsi': self._calculate_rsi(recent['close']),
            'macd': self._calculate_macd(recent['close']),
            'atr': recent['high'].values - recent['low'].values,
            'spread': 0.0001,  # Approximate
        }
    
    def _calculate_rsi(self, prices, period=14):
        """Calculate RSI"""
        import numpy as np
        deltas = np.diff(prices)
        seed = deltas[:period+1]
        up = seed[seed >= 0].sum() / period
        down = -seed[seed < 0].sum() / period
        rs = up / down if down != 0 else 0
        return 100 - (100 / (1 + rs))
    
    def _calculate_macd(self, prices, fast=12, slow=26):
        """Calculate MACD"""
        import pandas as pd
        ema_fast = pd.Series(prices).ewm(span=fast).mean()
        ema_slow = pd.Series(prices).ewm(span=slow).mean()
        return (ema_fast.iloc[-1] - ema_slow.iloc[-1])
    
    def _combine_signals(self, signals: List[tuple]) -> Dict:
        """Combine multiple strategy signals"""
        buy_score = 0
        sell_score = 0
        total_weight = 0
        
        for signal_result, weight in signals:
            if signal_result['signal'] == 'BUY':
                buy_score += signal_result['confidence'] * weight
            elif signal_result['signal'] == 'SELL':
                sell_score += signal_result['confidence'] * weight
            
            total_weight += weight
        
        # Normalize
        if total_weight > 0:
            buy_score /= total_weight
            sell_score /= total_weight
        
        # Determine final signal
        min_confidence = SIGNAL_THRESHOLDS['min_confidence'] * 100
        
        if buy_score > sell_score and buy_score > min_confidence:
            return {'signal': 'BUY', 'confidence': buy_score}
        elif sell_score > buy_score and sell_score > min_confidence:
            return {'signal': 'SELL', 'confidence': sell_score}
        else:
            return {'signal': 'NEUTRAL', 'confidence': 0}
    
    def execute_trade(self, symbol: str, signal: Dict):
        """Execute trade based on signal"""
        try:
            # Get account info
            account_info = self.mt5.get_account_info()
            balance = account_info['balance']
            
            # Get open positions
            open_positions = self.mt5.get_open_positions()
            
            # Validate with risk manager
            validation = self.risk_manager.validate_trade(
                symbol, signal['signal'], signal['confidence'],
                balance, open_positions
            )
            
            if not validation['approved']:
                print(f"⛔ Trade rejected: {validation['reason']}")
                return
            
            # Calculate position size
            current_price = self.mt5.get_current_price(symbol)
            stop_loss_pips = 20  # Example
            
            size_result = self.position_sizer.calculate_optimal_size(
                balance=balance,
                symbol=symbol,
                signal_confidence=signal['confidence'],
                stop_loss_pips=stop_loss_pips,
                current_atr=0.0015,  # Example
                avg_atr=0.0012,
            )
            
            lot_size = size_result['lot_size']
            
            print(f"\n💼 Executing Trade:")
            print(f"  Symbol: {symbol}")
            print(f"  Direction: {signal['signal']}")
            print(f"  Confidence: {signal['confidence']:.1f}%")
            print(f"  Lot Size: {lot_size:.2f}")
            print(f"  Risk: ${size_result['risk_amount']:.2f} ({size_result['risk_percentage']:.2f}%)")
            
            # Place order
            result = self.mt5.place_order(
                symbol=symbol,
                order_type=signal['signal'],
                volume=lot_size,
                comment="APEX_PREDATOR"
            )
            
            if result['success']:
                print(f"✅ Trade executed successfully! Ticket: {result['ticket']}")
                self.last_trade_time[symbol] = datetime.now()
            else:
                print(f"❌ Trade failed: {result.get('error', 'Unknown error')}")
            
        except Exception as e:
            print(f"❌ Trade execution error: {e}")
    
    def run(self):
        """Main trading loop"""
        if not self.initialize():
            return
        
        self.is_running = True
        symbols = self.firm_config['allowed_instruments']
        
        print(f"\n🚀 Starting APEX PREDATOR trading system...")
        print(f"📍 Monitoring {len(symbols)} instruments")
        print(f"⏰ Scan interval: 60 seconds\n")
        
        try:
            while self.is_running:
                print(f"\n{'='*70}")
                print(f"🕐 Scan Time: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
                print(f"{'='*70}")
                
                # Get account status
                account_info = self.mt5.get_account_info()
                print(f"💰 Balance: ${account_info['balance']:,.2f} | Equity: ${account_info['equity']:,.2f}")
                
                # Scan each symbol
                for symbol in symbols:
                    # Check cooldown
                    if symbol in self.last_trade_time:
                        time_since = (datetime.now() - self.last_trade_time[symbol]).seconds
                        if time_since < 3600:  # 1 hour cooldown
                            continue
                    
                    # Analyze market
                    signal = self.analyze_market(symbol)
                    
                    # Execute if strong signal
                    if signal['signal'] != 'NEUTRAL':
                        self.execute_trade(symbol, signal)
                
                # Performance report
                metrics = self.performance_tracker.calculate_metrics(1)
                if metrics['total_trades'] > 0:
                    print(f"\n📊 Today's Performance:")
                    print(f"  Trades: {metrics['total_trades']} | Win Rate: {metrics['win_rate']:.1%}")
                    print(f"  P&L: ${metrics['total_profit']:.2f}")
                
                # Sleep
                time.sleep(60)
                
        except KeyboardInterrupt:
            print("\n⏹️ Stopping APEX PREDATOR...")
            self.shutdown()
        except Exception as e:
            print(f"\n❌ Fatal error: {e}")
            self.shutdown()
    
    def shutdown(self):
        """Graceful shutdown"""
        print("\n🔚 Shutting down systems...")
        
        if self.mt5:
            self.mt5.disconnect()
        
        if self.performance_tracker:
            print(self.performance_tracker.generate_report(7))
        
        print("\n✅ APEX PREDATOR shutdown complete.")
        self.is_running = False


if __name__ == "__main__":
    print("""
    ╔══════════════════════════════════════════════════════════════╗
    ║                    APEX PREDATOR v2.0                        ║
    ║          Elite Forex Trading System for Prop Firms           ║
    ║                                                              ║
    ║  🦅 Quantum-Enhanced Multi-Strategy Trading                  ║
    ║  🤖 Advanced AI & Machine Learning                           ║
    ║  🛡️  Professional Risk Management                            ║
    ║  📊 Real-time Performance Analytics                          ║
    ╚══════════════════════════════════════════════════════════════╝
    """)
    
    apex = APEXPredator()
    apex.run()
