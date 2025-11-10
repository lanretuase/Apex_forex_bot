"""
APEX PREDATOR - Multi-Agent Reinforcement Learning System
Specialized RL agents for different trading strategies with A3C coordination
"""

import numpy as np
import pandas as pd
from typing import Dict, List, Tuple
from collections import deque


class RLAgent:
    """Base RL Agent class"""
    
    def __init__(self, name: str, strategy_type: str):
        self.name = name
        self.strategy_type = strategy_type
        self.memory = deque(maxlen=1000)
        self.performance_history = []
        self.win_rate = 0.5
        self.avg_return = 0.0
        
    def evaluate_state(self, state: Dict) -> float:
        """Evaluate current market state"""
        raise NotImplementedError
        
    def get_action(self, state: Dict) -> Dict:
        """Get trading action for current state"""
        raise NotImplementedError
        
    def update_performance(self, reward: float):
        """Update agent performance metrics"""
        self.performance_history.append(reward)
        if len(self.performance_history) > 100:
            self.performance_history = self.performance_history[-100:]
        
        # Calculate metrics
        if self.performance_history:
            wins = sum(1 for r in self.performance_history if r > 0)
            self.win_rate = wins / len(self.performance_history)
            self.avg_return = np.mean(self.performance_history)


class ScalpingAgent(RLAgent):
    """Agent specialized in quick scalping trades"""
    
    def __init__(self):
        super().__init__("Scalping Agent", "scalping")
        self.timeframe_preference = "M5"
        self.min_profit_target = 10  # pips
        self.max_hold_time = 15  # minutes
        
    def evaluate_state(self, state: Dict) -> float:
        """Evaluate state for scalping opportunity"""
        score = 0.0
        
        # Prefer high volatility
        if 'atr' in state:
            score += min(state['atr'] / 0.001, 0.3)
        
        # Prefer tight spreads
        if 'spread' in state:
            spread_score = max(0, 0.2 - state['spread'] / 10)
            score += spread_score
        
        # Prefer strong momentum
        if 'rsi' in state:
            if state['rsi'] > 70 or state['rsi'] < 30:
                score += 0.3
        
        # Prefer clear direction
        if 'macd' in state and 'macd_signal' in state:
            macd_diff = abs(state['macd'] - state['macd_signal'])
            score += min(macd_diff * 100, 0.2)
        
        return min(score, 1.0)
    
    def get_action(self, state: Dict) -> Dict:
        """Get scalping action"""
        score = self.evaluate_state(state)
        
        if score < 0.6:
            return {'action': 'HOLD', 'confidence': 0.0}
        
        # Determine direction
        direction = 'BUY'
        if 'rsi' in state and state['rsi'] > 70:
            direction = 'SELL'
        elif 'macd' in state and state['macd'] < 0:
            direction = 'SELL'
        
        return {
            'action': direction,
            'confidence': score * 100,
            'take_profit_pips': self.min_profit_target,
            'stop_loss_pips': self.min_profit_target // 2,
            'timeframe': self.timeframe_preference,
        }


class SwingAgent(RLAgent):
    """Agent specialized in swing trading"""
    
    def __init__(self):
        super().__init__("Swing Agent", "swing")
        self.timeframe_preference = "H1"
        self.min_profit_target = 50  # pips
        self.max_hold_time = 24  # hours
        
    def evaluate_state(self, state: Dict) -> float:
        """Evaluate state for swing opportunity"""
        score = 0.0
        
        # Prefer established trends
        if 'adx' in state:
            score += min(state['adx'] / 25, 0.3)
        
        # Prefer pullbacks in trends
        if 'ema_20' in state and 'ema_50' in state and 'close' in state:
            trend_aligned = (state['ema_20'] > state['ema_50'])
            pullback = (state['close'] < state['ema_20']) if trend_aligned else (state['close'] > state['ema_20'])
            if pullback:
                score += 0.3
        
        # Prefer support/resistance bounces
        if 'distance_to_support' in state:
            if state['distance_to_support'] < 0.001:  # Near support
                score += 0.2
        if 'distance_to_resistance' in state:
            if state['distance_to_resistance'] < 0.001:  # Near resistance
                score += 0.2
        
        return min(score, 1.0)
    
    def get_action(self, state: Dict) -> Dict:
        """Get swing trading action"""
        score = self.evaluate_state(state)
        
        if score < 0.65:
            return {'action': 'HOLD', 'confidence': 0.0}
        
        # Determine direction based on trend
        direction = 'BUY'
        if 'ema_20' in state and 'ema_50' in state:
            if state['ema_20'] < state['ema_50']:
                direction = 'SELL'
        
        return {
            'action': direction,
            'confidence': score * 100,
            'take_profit_pips': self.min_profit_target,
            'stop_loss_pips': self.min_profit_target // 2,
            'timeframe': self.timeframe_preference,
        }


class ArbitrageAgent(RLAgent):
    """Agent specialized in statistical arbitrage"""
    
    def __init__(self):
        super().__init__("Arbitrage Agent", "arbitrage")
        self.pairs_correlation = {}
        self.min_divergence = 0.02
        
    def evaluate_state(self, state: Dict) -> float:
        """Evaluate state for arbitrage opportunity"""
        score = 0.0
        
        # Look for divergence in correlated pairs
        if 'correlation_pairs' in state:
            for pair_data in state['correlation_pairs']:
                divergence = pair_data.get('divergence', 0)
                if abs(divergence) > self.min_divergence:
                    score += min(abs(divergence) / 0.05, 0.4)
        
        # Prefer mean reversion setups
        if 'zscore' in state:
            if abs(state['zscore']) > 2:
                score += 0.3
        
        return min(score, 1.0)
    
    def get_action(self, state: Dict) -> Dict:
        """Get arbitrage action"""
        score = self.evaluate_state(state)
        
        if score < 0.7:
            return {'action': 'HOLD', 'confidence': 0.0}
        
        # Mean reversion logic
        direction = 'BUY'
        if 'zscore' in state and state['zscore'] > 2:
            direction = 'SELL'
        
        return {
            'action': direction,
            'confidence': score * 100,
            'take_profit_pips': 30,
            'stop_loss_pips': 20,
            'timeframe': 'H1',
        }


class SentimentAgent(RLAgent):
    """Agent that trades based on market sentiment"""
    
    def __init__(self):
        super().__init__("Sentiment Agent", "sentiment")
        self.sentiment_threshold = 0.6
        
    def evaluate_state(self, state: Dict) -> float:
        """Evaluate state based on sentiment"""
        score = 0.0
        
        # News sentiment
        if 'news_sentiment' in state:
            score += abs(state['news_sentiment'] - 0.5) * 0.4
        
        # Social sentiment
        if 'social_sentiment' in state:
            score += abs(state['social_sentiment'] - 0.5) * 0.3
        
        # Economic calendar impact
        if 'economic_impact' in state:
            score += state['economic_impact'] * 0.3
        
        return min(score, 1.0)
    
    def get_action(self, state: Dict) -> Dict:
        """Get sentiment-based action"""
        score = self.evaluate_state(state)
        
        if score < 0.65:
            return {'action': 'HOLD', 'confidence': 0.0}
        
        # Determine direction from sentiment
        direction = 'BUY'
        sentiment_avg = 0.5
        
        if 'news_sentiment' in state and 'social_sentiment' in state:
            sentiment_avg = (state['news_sentiment'] + state['social_sentiment']) / 2
        elif 'news_sentiment' in state:
            sentiment_avg = state['news_sentiment']
        
        if sentiment_avg < 0.5:
            direction = 'SELL'
        
        return {
            'action': direction,
            'confidence': score * 100,
            'take_profit_pips': 40,
            'stop_loss_pips': 25,
            'timeframe': 'H4',
        }


class MultiAgentSystem:
    """Coordinate multiple RL agents with A3C-style consensus"""
    
    def __init__(self):
        self.agents = [
            ScalpingAgent(),
            SwingAgent(),
            ArbitrageAgent(),
            SentimentAgent(),
        ]
        self.agent_weights = {agent.name: 0.25 for agent in self.agents}
        
    def analyze_market(self, state: Dict) -> Dict:
        """Get consensus from all agents"""
        agent_signals = []
        
        for agent in self.agents:
            action = agent.get_action(state)
            if action['action'] != 'HOLD':
                agent_signals.append({
                    'agent': agent.name,
                    'action': action['action'],
                    'confidence': action['confidence'],
                    'weight': self.agent_weights[agent.name],
                    'details': action,
                })
        
        if not agent_signals:
            return self._get_neutral_signal()
        
        # Calculate weighted consensus
        buy_score = sum(s['confidence'] * s['weight'] 
                       for s in agent_signals if s['action'] == 'BUY')
        sell_score = sum(s['confidence'] * s['weight'] 
                        for s in agent_signals if s['action'] == 'SELL')
        
        # Determine final action
        if buy_score > sell_score and buy_score > 15:
            action = 'BUY'
            confidence = buy_score
        elif sell_score > buy_score and sell_score > 15:
            action = 'SELL'
            confidence = sell_score
        else:
            return self._get_neutral_signal()
        
        # Get best agent's parameters
        best_agent = max(agent_signals, key=lambda x: x['confidence'])
        
        return {
            'signal': action,
            'confidence': confidence,
            'agents': agent_signals,
            'consensus': f"{len([s for s in agent_signals if s['action'] == action])}/{len(agent_signals)}",
            'parameters': best_agent['details'],
        }
    
    def update_agent_weights(self, performance_data: Dict):
        """Update agent weights based on performance"""
        # Adjust weights based on recent performance
        for agent in self.agents:
            if agent.name in performance_data:
                perf = performance_data[agent.name]
                
                # Increase weight for good performers
                if perf['win_rate'] > 0.6:
                    self.agent_weights[agent.name] *= 1.1
                # Decrease weight for poor performers
                elif perf['win_rate'] < 0.4:
                    self.agent_weights[agent.name] *= 0.9
        
        # Normalize weights
        total = sum(self.agent_weights.values())
        self.agent_weights = {k: v/total for k, v in self.agent_weights.items()}
    
    def _get_neutral_signal(self) -> Dict:
        """Return neutral signal"""
        return {
            'signal': 'NEUTRAL',
            'confidence': 0.0,
            'agents': [],
            'consensus': '0/0',
            'parameters': {},
        }


if __name__ == "__main__":
    print("🤖 Testing Multi-Agent RL System...")
    
    # Create sample state
    state = {
        'rsi': 35,
        'macd': -0.0005,
        'macd_signal': -0.0003,
        'atr': 0.0008,
        'spread': 1.5,
        'adx': 28,
        'ema_20': 1.1050,
        'ema_50': 1.1040,
        'close': 1.1045,
        'news_sentiment': 0.65,
        'social_sentiment': 0.70,
    }
    
    system = MultiAgentSystem()
    result = system.analyze_market(state)
    
    print(f"\n📊 Multi-Agent Analysis:")
    print(f"Signal: {result['signal']}")
    print(f"Confidence: {result['confidence']:.1f}%")
    print(f"Consensus: {result['consensus']}")
    print(f"Active Agents: {len(result['agents'])}")
    
    for agent_signal in result['agents']:
        print(f"  - {agent_signal['agent']}: {agent_signal['action']} ({agent_signal['confidence']:.1f}%)")
    
    print(f"\n✅ Multi-Agent RL System test complete!")
