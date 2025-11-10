"""
APEX PREDATOR - MetaTrader 5 Connector
Handle MT5 connection, data retrieval, and order execution
"""

import MetaTrader5 as mt5
import pandas as pd
import numpy as np
from datetime import datetime, timedelta
from typing import Dict, List, Optional, Tuple
import time


class MT5Connector:
    """
    MetaTrader 5 connection and trading interface
    """
    
    def __init__(self, login: int, password: str, server: str):
        self.login = login
        self.password = password
        self.server = server
        self.connected = False
        self.account_info = None
        
    def connect(self) -> bool:
        """Connect to MT5 terminal"""
        try:
            # Initialize MT5
            if not mt5.initialize():
                print(f"❌ MT5 initialize() failed, error code: {mt5.last_error()}")
                return False
            
            # Login to account
            authorized = mt5.login(self.login, password=self.password, server=self.server)
            
            if not authorized:
                print(f"❌ Failed to connect to account #{self.login}")
                print(f"Error code: {mt5.last_error()}")
                mt5.shutdown()
                return False
            
            self.connected = True
            self.account_info = mt5.account_info()
            
            print(f"✅ Connected to MT5 account #{self.login}")
            print(f"Server: {self.server}")
            print(f"Balance: ${self.account_info.balance:.2f}")
            print(f"Equity: ${self.account_info.equity:.2f}")
            
            return True
            
        except Exception as e:
            print(f"❌ Connection error: {e}")
            return False
    
    def disconnect(self):
        """Disconnect from MT5"""
        if self.connected:
            mt5.shutdown()
            self.connected = False
            print("✅ Disconnected from MT5")
    
    def get_account_info(self) -> Dict:
        """Get current account information"""
        if not self.connected:
            return {}
        
        info = mt5.account_info()
        if info is None:
            return {}
        
        return {
            'balance': info.balance,
            'equity': info.equity,
            'margin': info.margin,
            'free_margin': info.margin_free,
            'margin_level': info.margin_level,
            'profit': info.profit,
            'credit': info.credit,
            'leverage': info.leverage,
        }
    
    def get_historical_data(self, symbol: str, timeframe: str, bars: int = 500) -> pd.DataFrame:
        """
        Get historical price data
        
        Args:
            symbol: Trading symbol (e.g., 'EURUSD')
            timeframe: Timeframe (M1, M5, M15, M30, H1, H4, D1)
            bars: Number of bars to retrieve
            
        Returns:
            DataFrame with OHLCV data
        """
        if not self.connected:
            print("❌ Not connected to MT5")
            return pd.DataFrame()
        
        # Map timeframe string to MT5 constant
        timeframe_map = {
            'M1': mt5.TIMEFRAME_M1,
            'M5': mt5.TIMEFRAME_M5,
            'M15': mt5.TIMEFRAME_M15,
            'M30': mt5.TIMEFRAME_M30,
            'H1': mt5.TIMEFRAME_H1,
            'H4': mt5.TIMEFRAME_H4,
            'D1': mt5.TIMEFRAME_D1,
        }
        
        tf = timeframe_map.get(timeframe, mt5.TIMEFRAME_H1)
        
        # Get rates
        rates = mt5.copy_rates_from_pos(symbol, tf, 0, bars)
        
        if rates is None or len(rates) == 0:
            print(f"❌ Failed to get historical data for {symbol}")
            return pd.DataFrame()
        
        # Create DataFrame
        df = pd.DataFrame(rates)
        df['time'] = pd.to_datetime(df['time'], unit='s')
        
        # Rename columns
        df.rename(columns={
            'time': 'timestamp',
            'open': 'open',
            'high': 'high',
            'low': 'low',
            'close': 'close',
            'tick_volume': 'volume',
        }, inplace=True)
        
        return df[['timestamp', 'open', 'high', 'low', 'close', 'volume']]
    
    def get_current_price(self, symbol: str) -> Optional[Dict]:
        """Get current bid/ask prices"""
        if not self.connected:
            return None
        
        tick = mt5.symbol_info_tick(symbol)
        
        if tick is None:
            return None
        
        return {
            'bid': tick.bid,
            'ask': tick.ask,
            'spread': tick.ask - tick.bid,
            'time': datetime.fromtimestamp(tick.time),
        }
    
    def place_order(self, symbol: str, order_type: str, volume: float,
                   sl: float = 0, tp: float = 0, comment: str = "APEX") -> Dict:
        """
        Place market order
        
        Args:
            symbol: Trading symbol
            order_type: 'BUY' or 'SELL'
            volume: Lot size
            sl: Stop loss price (0 = no SL)
            tp: Take profit price (0 = no TP)
            comment: Order comment
            
        Returns:
            Dict with order result
        """
        if not self.connected:
            return {'success': False, 'error': 'Not connected'}
        
        # Get current price
        tick = mt5.symbol_info_tick(symbol)
        if tick is None:
            return {'success': False, 'error': 'Failed to get price'}
        
        # Prepare request
        if order_type == 'BUY':
            order_type_mt5 = mt5.ORDER_TYPE_BUY
            price = tick.ask
        else:
            order_type_mt5 = mt5.ORDER_TYPE_SELL
            price = tick.bid
        
        request = {
            "action": mt5.TRADE_ACTION_DEAL,
            "symbol": symbol,
            "volume": volume,
            "type": order_type_mt5,
            "price": price,
            "sl": sl,
            "tp": tp,
            "deviation": 10,
            "magic": 12345678,
            "comment": comment,
            "type_time": mt5.ORDER_TIME_GTC,
            "type_filling": mt5.ORDER_FILLING_IOC,
        }
        
        # Send order
        result = mt5.order_send(request)
        
        if result.retcode != mt5.TRADE_RETCODE_DONE:
            return {
                'success': False,
                'error': f"Order failed: {result.retcode}",
                'comment': result.comment,
            }
        
        return {
            'success': True,
            'ticket': result.order,
            'volume': result.volume,
            'price': result.price,
            'order_type': order_type,
            'comment': result.comment,
        }
    
    def modify_position(self, ticket: int, sl: float = None, tp: float = None) -> Dict:
        """Modify stop loss and take profit of position"""
        if not self.connected:
            return {'success': False, 'error': 'Not connected'}
        
        # Get position
        position = mt5.positions_get(ticket=ticket)
        if not position:
            return {'success': False, 'error': 'Position not found'}
        
        position = position[0]
        
        # Prepare modification request
        request = {
            "action": mt5.TRADE_ACTION_SLTP,
            "position": ticket,
            "sl": sl if sl is not None else position.sl,
            "tp": tp if tp is not None else position.tp,
        }
        
        result = mt5.order_send(request)
        
        if result.retcode != mt5.TRADE_RETCODE_DONE:
            return {
                'success': False,
                'error': f"Modification failed: {result.retcode}",
            }
        
        return {'success': True, 'ticket': ticket}
    
    def close_position(self, ticket: int) -> Dict:
        """Close position by ticket"""
        if not self.connected:
            return {'success': False, 'error': 'Not connected'}
        
        # Get position
        position = mt5.positions_get(ticket=ticket)
        if not position:
            return {'success': False, 'error': 'Position not found'}
        
        position = position[0]
        
        # Prepare close request
        if position.type == mt5.ORDER_TYPE_BUY:
            order_type = mt5.ORDER_TYPE_SELL
            price = mt5.symbol_info_tick(position.symbol).bid
        else:
            order_type = mt5.ORDER_TYPE_BUY
            price = mt5.symbol_info_tick(position.symbol).ask
        
        request = {
            "action": mt5.TRADE_ACTION_DEAL,
            "symbol": position.symbol,
            "volume": position.volume,
            "type": order_type,
            "position": ticket,
            "price": price,
            "deviation": 10,
            "magic": 12345678,
            "comment": "APEX_CLOSE",
            "type_time": mt5.ORDER_TIME_GTC,
            "type_filling": mt5.ORDER_FILLING_IOC,
        }
        
        result = mt5.order_send(request)
        
        if result.retcode != mt5.TRADE_RETCODE_DONE:
            return {
                'success': False,
                'error': f"Close failed: {result.retcode}",
            }
        
        return {
            'success': True,
            'ticket': ticket,
            'profit': position.profit,
        }
    
    def get_open_positions(self) -> List[Dict]:
        """Get all open positions"""
        if not self.connected:
            return []
        
        positions = mt5.positions_get()
        if positions is None:
            return []
        
        result = []
        for pos in positions:
            result.append({
                'ticket': pos.ticket,
                'symbol': pos.symbol,
                'type': 'BUY' if pos.type == mt5.ORDER_TYPE_BUY else 'SELL',
                'volume': pos.volume,
                'open_price': pos.price_open,
                'current_price': pos.price_current,
                'sl': pos.sl,
                'tp': pos.tp,
                'profit': pos.profit,
                'open_time': datetime.fromtimestamp(pos.time),
            })
        
        return result
    
    def get_trade_history(self, days: int = 7) -> List[Dict]:
        """Get trade history for last N days"""
        if not self.connected:
            return []
        
        from_date = datetime.now() - timedelta(days=days)
        to_date = datetime.now()
        
        deals = mt5.history_deals_get(from_date, to_date)
        if deals is None:
            return []
        
        result = []
        for deal in deals:
            if deal.entry == mt5.DEAL_ENTRY_IN or deal.entry == mt5.DEAL_ENTRY_OUT:
                result.append({
                    'ticket': deal.ticket,
                    'order': deal.order,
                    'symbol': deal.symbol,
                    'type': 'BUY' if deal.type == mt5.ORDER_TYPE_BUY else 'SELL',
                    'volume': deal.volume,
                    'price': deal.price,
                    'profit': deal.profit,
                    'time': datetime.fromtimestamp(deal.time),
                    'entry': 'IN' if deal.entry == mt5.DEAL_ENTRY_IN else 'OUT',
                })
        
        return result


if __name__ == "__main__":
    print("🔌 Testing MT5 Connector...")
    
    # Test connection (use your credentials)
    connector = MT5Connector(
        login=67439856,
        password='Project@@2025',
        server='FXTM-MT5'
    )
    
    if connector.connect():
        # Get account info
        info = connector.get_account_info()
        print(f"\n📊 Account Info:")
        print(f"Balance: ${info['balance']:.2f}")
        print(f"Equity: ${info['equity']:.2f}")
        print(f"Free Margin: ${info['free_margin']:.2f}")
        
        # Get historical data
        print(f"\n📈 Fetching EURUSD data...")
        data = connector.get_historical_data('EURUSD', 'H1', 100)
        print(f"Retrieved {len(data)} bars")
        print(data.tail())
        
        # Get current price
        price = connector.get_current_price('EURUSD')
        if price:
            print(f"\n💹 Current EURUSD Price:")
            print(f"Bid: {price['bid']:.5f}")
            print(f"Ask: {price['ask']:.5f}")
            print(f"Spread: {price['spread']:.5f}")
        
        # Get open positions
        positions = connector.get_open_positions()
        print(f"\n📋 Open Positions: {len(positions)}")
        
        connector.disconnect()
    
    print(f"\n✅ MT5 Connector test complete!")
