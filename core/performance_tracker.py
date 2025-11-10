"""
APEX PREDATOR - Performance Tracker
Track and analyze trading performance with advanced metrics
"""

import numpy as np
import pandas as pd
from datetime import datetime, timedelta
from typing import Dict, List
import json
import os


class PerformanceTracker:
    """
    Track trading performance and calculate metrics
    """
    
    def __init__(self, data_dir: str = "data/performance"):
        self.data_dir = data_dir
        os.makedirs(data_dir, exist_ok=True)
        
        self.trades = []
        self.daily_stats = {}
        
        # Load existing data
        self._load_data()
        
    def add_trade(self, trade: Dict):
        """Add completed trade to history"""
        trade['timestamp'] = datetime.now().isoformat()
        self.trades.append(trade)
        
        # Update daily stats
        date_key = datetime.now().strftime('%Y-%m-%d')
        if date_key not in self.daily_stats:
            self.daily_stats[date_key] = {
                'trades': 0,
                'wins': 0,
                'losses': 0,
                'profit': 0.0,
            }
        
        self.daily_stats[date_key]['trades'] += 1
        self.daily_stats[date_key]['profit'] += trade.get('profit', 0)
        
        if trade.get('profit', 0) > 0:
            self.daily_stats[date_key]['wins'] += 1
        else:
            self.daily_stats[date_key]['losses'] += 1
        
        # Save to file
        self._save_data()
    
    def calculate_metrics(self, days: int = 30) -> Dict:
        """Calculate performance metrics"""
        if not self.trades:
            return self._get_empty_metrics()
        
        # Filter trades by date range
        cutoff = datetime.now() - timedelta(days=days)
        recent_trades = [
            t for t in self.trades 
            if datetime.fromisoformat(t['timestamp']) > cutoff
        ]
        
        if not recent_trades:
            return self._get_empty_metrics()
        
        # Extract profits
        profits = [t.get('profit', 0) for t in recent_trades]
        wins = [p for p in profits if p > 0]
        losses = [p for p in profits if p < 0]
        
        # Basic metrics
        total_trades = len(profits)
        winning_trades = len(wins)
        losing_trades = len(losses)
        
        win_rate = winning_trades / total_trades if total_trades > 0 else 0
        
        total_profit = sum(profits)
        gross_profit = sum(wins) if wins else 0
        gross_loss = abs(sum(losses)) if losses else 0
        
        avg_win = np.mean(wins) if wins else 0
        avg_loss = abs(np.mean(losses)) if losses else 0
        
        # Risk metrics
        profit_factor = gross_profit / gross_loss if gross_loss > 0 else 0
        
        # Sharpe Ratio
        if len(profits) > 1:
            sharpe = self._calculate_sharpe(profits)
        else:
            sharpe = 0
        
        # Sortino Ratio
        if len(profits) > 1:
            sortino = self._calculate_sortino(profits)
        else:
            sortino = 0
        
        # Maximum Drawdown
        max_dd, max_dd_pct = self._calculate_max_drawdown(profits)
        
        # Consecutive wins/losses
        max_consecutive_wins = self._max_consecutive(profits, positive=True)
        max_consecutive_losses = self._max_consecutive(profits, positive=False)
        
        # Expectancy
        expectancy = (win_rate * avg_win) - ((1 - win_rate) * avg_loss)
        
        return {
            'total_trades': total_trades,
            'winning_trades': winning_trades,
            'losing_trades': losing_trades,
            'win_rate': win_rate,
            'total_profit': total_profit,
            'gross_profit': gross_profit,
            'gross_loss': gross_loss,
            'avg_win': avg_win,
            'avg_loss': avg_loss,
            'profit_factor': profit_factor,
            'sharpe_ratio': sharpe,
            'sortino_ratio': sortino,
            'max_drawdown': max_dd,
            'max_drawdown_pct': max_dd_pct,
            'max_consecutive_wins': max_consecutive_wins,
            'max_consecutive_losses': max_consecutive_losses,
            'expectancy': expectancy,
            'risk_reward_ratio': avg_win / avg_loss if avg_loss > 0 else 0,
        }
    
    def _calculate_sharpe(self, returns: List[float], risk_free_rate: float = 0.0) -> float:
        """Calculate Sharpe Ratio"""
        if len(returns) < 2:
            return 0
        
        excess_returns = np.array(returns) - risk_free_rate
        
        if np.std(excess_returns) == 0:
            return 0
        
        sharpe = np.mean(excess_returns) / np.std(excess_returns)
        
        # Annualize (assuming daily trading)
        sharpe *= np.sqrt(252)
        
        return sharpe
    
    def _calculate_sortino(self, returns: List[float], target_return: float = 0.0) -> float:
        """Calculate Sortino Ratio"""
        if len(returns) < 2:
            return 0
        
        excess_returns = np.array(returns) - target_return
        downside_returns = excess_returns[excess_returns < 0]
        
        if len(downside_returns) == 0:
            return 0
        
        downside_std = np.std(downside_returns)
        
        if downside_std == 0:
            return 0
        
        sortino = np.mean(excess_returns) / downside_std
        
        # Annualize
        sortino *= np.sqrt(252)
        
        return sortino
    
    def _calculate_max_drawdown(self, returns: List[float]) -> tuple:
        """Calculate maximum drawdown"""
        if not returns:
            return 0, 0
        
        cumulative = np.cumsum(returns)
        running_max = np.maximum.accumulate(cumulative)
        drawdown = cumulative - running_max
        
        max_dd = abs(np.min(drawdown))
        
        # Calculate percentage drawdown
        if running_max[np.argmin(drawdown)] > 0:
            max_dd_pct = (max_dd / running_max[np.argmin(drawdown)]) * 100
        else:
            max_dd_pct = 0
        
        return max_dd, max_dd_pct
    
    def _max_consecutive(self, profits: List[float], positive: bool = True) -> int:
        """Calculate maximum consecutive wins or losses"""
        if not profits:
            return 0
        
        max_streak = 0
        current_streak = 0
        
        for profit in profits:
            if (positive and profit > 0) or (not positive and profit < 0):
                current_streak += 1
                max_streak = max(max_streak, current_streak)
            else:
                current_streak = 0
        
        return max_streak
    
    def get_daily_performance(self, days: int = 30) -> pd.DataFrame:
        """Get daily performance summary"""
        cutoff = datetime.now() - timedelta(days=days)
        cutoff_str = cutoff.strftime('%Y-%m-%d')
        
        # Filter daily stats
        filtered_stats = {
            date: stats 
            for date, stats in self.daily_stats.items() 
            if date >= cutoff_str
        }
        
        if not filtered_stats:
            return pd.DataFrame()
        
        df = pd.DataFrame.from_dict(filtered_stats, orient='index')
        df.index = pd.to_datetime(df.index)
        df = df.sort_index()
        
        # Calculate win rate
        df['win_rate'] = df['wins'] / df['trades']
        
        # Calculate cumulative profit
        df['cumulative_profit'] = df['profit'].cumsum()
        
        return df
    
    def generate_report(self, days: int = 30) -> str:
        """Generate performance report"""
        metrics = self.calculate_metrics(days)
        
        report = f"""
╔══════════════════════════════════════════════════════════════╗
║         APEX PREDATOR - Performance Report ({days} days)         ║
╚══════════════════════════════════════════════════════════════╝

📊 TRADING STATISTICS
─────────────────────────────────────────────────────────────
Total Trades:           {metrics['total_trades']}
Winning Trades:         {metrics['winning_trades']}
Losing Trades:          {metrics['losing_trades']}
Win Rate:               {metrics['win_rate']:.1%}

💰 PROFIT & LOSS
─────────────────────────────────────────────────────────────
Total Profit:           ${metrics['total_profit']:.2f}
Gross Profit:           ${metrics['gross_profit']:.2f}
Gross Loss:             ${metrics['gross_loss']:.2f}
Average Win:            ${metrics['avg_win']:.2f}
Average Loss:           ${metrics['avg_loss']:.2f}

📈 PERFORMANCE METRICS
─────────────────────────────────────────────────────────────
Profit Factor:          {metrics['profit_factor']:.2f}
Risk/Reward Ratio:      {metrics['risk_reward_ratio']:.2f}
Expectancy:             ${metrics['expectancy']:.2f}
Sharpe Ratio:           {metrics['sharpe_ratio']:.2f}
Sortino Ratio:          {metrics['sortino_ratio']:.2f}

📉 RISK METRICS
─────────────────────────────────────────────────────────────
Max Drawdown:           ${metrics['max_drawdown']:.2f}
Max Drawdown %:         {metrics['max_drawdown_pct']:.1f}%
Max Consecutive Wins:   {metrics['max_consecutive_wins']}
Max Consecutive Losses: {metrics['max_consecutive_losses']}

═══════════════════════════════════════════════════════════════
        """
        
        return report
    
    def _get_empty_metrics(self) -> Dict:
        """Return empty metrics dict"""
        return {
            'total_trades': 0,
            'winning_trades': 0,
            'losing_trades': 0,
            'win_rate': 0,
            'total_profit': 0,
            'gross_profit': 0,
            'gross_loss': 0,
            'avg_win': 0,
            'avg_loss': 0,
            'profit_factor': 0,
            'sharpe_ratio': 0,
            'sortino_ratio': 0,
            'max_drawdown': 0,
            'max_drawdown_pct': 0,
            'max_consecutive_wins': 0,
            'max_consecutive_losses': 0,
            'expectancy': 0,
            'risk_reward_ratio': 0,
        }
    
    def _save_data(self):
        """Save performance data to file"""
        data = {
            'trades': self.trades,
            'daily_stats': self.daily_stats,
        }
        
        filepath = os.path.join(self.data_dir, 'performance_data.json')
        with open(filepath, 'w') as f:
            json.dump(data, f, indent=2)
    
    def _load_data(self):
        """Load performance data from file"""
        filepath = os.path.join(self.data_dir, 'performance_data.json')
        
        if os.path.exists(filepath):
            try:
                with open(filepath, 'r') as f:
                    data = json.load(f)
                    self.trades = data.get('trades', [])
                    self.daily_stats = data.get('daily_stats', {})
            except Exception as e:
                print(f"⚠️ Error loading performance data: {e}")


if __name__ == "__main__":
    print("📊 Testing Performance Tracker...")
    
    tracker = PerformanceTracker()
    
    # Add sample trades
    sample_trades = [
        {'symbol': 'EURUSD', 'profit': 150, 'type': 'BUY'},
        {'symbol': 'GBPUSD', 'profit': -80, 'type': 'SELL'},
        {'symbol': 'USDJPY', 'profit': 200, 'type': 'BUY'},
        {'symbol': 'AUDUSD', 'profit': 120, 'type': 'BUY'},
        {'symbol': 'EURUSD', 'profit': -60, 'type': 'SELL'},
        {'symbol': 'GBPUSD', 'profit': 180, 'type': 'BUY'},
    ]
    
    for trade in sample_trades:
        tracker.add_trade(trade)
    
    # Generate report
    print(tracker.generate_report(30))
    
    # Get metrics
    metrics = tracker.calculate_metrics(30)
    print(f"\n📈 Profit Factor: {metrics['profit_factor']:.2f}")
    print(f"📊 Win Rate: {metrics['win_rate']:.1%}")
    print(f"💰 Total Profit: ${metrics['total_profit']:.2f}")
    
    print(f"\n✅ Performance Tracker test complete!")
