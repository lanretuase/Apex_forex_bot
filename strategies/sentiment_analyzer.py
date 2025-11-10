"""
APEX PREDATOR - Sentiment Analyzer
Multi-source NLP sentiment analysis from news, social media, and economic data
"""

import numpy as np
import pandas as pd
from typing import Dict, List
from datetime import datetime, timedelta


class SentimentAnalyzer:
    """
    Analyze market sentiment from multiple sources
    """
    
    def __init__(self):
        self.name = "Sentiment Analyzer"
        self.version = "2.0"
        
        # Sentiment keywords
        self.bullish_keywords = [
            'bullish', 'surge', 'rally', 'gain', 'rise', 'strong',
            'positive', 'optimistic', 'growth', 'high', 'increase'
        ]
        
        self.bearish_keywords = [
            'bearish', 'drop', 'fall', 'decline', 'weak', 'negative',
            'pessimistic', 'low', 'decrease', 'crash', 'plunge'
        ]
        
        # Economic event impact levels
        self.high_impact_events = [
            'NFP', 'FOMC', 'GDP', 'CPI', 'Interest Rate',
            'Central Bank', 'Employment', 'Trade Balance'
        ]
        
    def analyze_sentiment(self, symbol: str, news_data: List[Dict] = None,
                         social_data: List[Dict] = None,
                         economic_calendar: List[Dict] = None) -> Dict:
        """
        Comprehensive sentiment analysis
        
        Args:
            symbol: Currency pair
            news_data: List of news articles
            social_data: List of social media posts
            economic_calendar: List of economic events
            
        Returns:
            Dict with sentiment analysis
        """
        try:
            # Analyze news sentiment
            news_sentiment = self._analyze_news_sentiment(news_data) if news_data else 0.5
            
            # Analyze social sentiment
            social_sentiment = self._analyze_social_sentiment(social_data) if social_data else 0.5
            
            # Analyze economic calendar impact
            economic_impact = self._analyze_economic_calendar(economic_calendar) if economic_calendar else 0.5
            
            # Calculate composite sentiment
            composite_sentiment = (
                0.4 * news_sentiment +
                0.3 * social_sentiment +
                0.3 * economic_impact
            )
            
            # Determine signal
            signal = 'NEUTRAL'
            if composite_sentiment > 0.65:
                signal = 'BUY'
            elif composite_sentiment < 0.35:
                signal = 'SELL'
            
            # Calculate confidence
            confidence = abs(composite_sentiment - 0.5) * 200
            
            return {
                'signal': signal,
                'confidence': float(confidence),
                'composite_sentiment': float(composite_sentiment),
                'news_sentiment': float(news_sentiment),
                'social_sentiment': float(social_sentiment),
                'economic_impact': float(economic_impact),
                'sentiment_strength': self._calculate_sentiment_strength(
                    news_sentiment, social_sentiment, economic_impact
                ),
            }
            
        except Exception as e:
            print(f"⚠️ Sentiment analysis error: {e}")
            return self._get_neutral_signal()
    
    def _analyze_news_sentiment(self, news_data: List[Dict]) -> float:
        """Analyze sentiment from news articles"""
        if not news_data:
            return 0.5
        
        sentiments = []
        
        for article in news_data:
            title = article.get('title', '').lower()
            content = article.get('content', '').lower()
            text = title + ' ' + content
            
            # Count bullish/bearish keywords
            bullish_count = sum(1 for word in self.bullish_keywords if word in text)
            bearish_count = sum(1 for word in self.bearish_keywords if word in text)
            
            # Calculate article sentiment
            if bullish_count + bearish_count > 0:
                sentiment = bullish_count / (bullish_count + bearish_count)
            else:
                sentiment = 0.5
            
            # Weight by recency
            pub_date = article.get('published_date', datetime.now())
            recency_weight = self._calculate_recency_weight(pub_date)
            
            sentiments.append(sentiment * recency_weight)
        
        # Average sentiment
        return np.mean(sentiments) if sentiments else 0.5
    
    def _analyze_social_sentiment(self, social_data: List[Dict]) -> float:
        """Analyze sentiment from social media"""
        if not social_data:
            return 0.5
        
        sentiments = []
        
        for post in social_data:
            text = post.get('text', '').lower()
            
            # Count bullish/bearish keywords
            bullish_count = sum(1 for word in self.bullish_keywords if word in text)
            bearish_count = sum(1 for word in self.bearish_keywords if word in text)
            
            # Calculate post sentiment
            if bullish_count + bearish_count > 0:
                sentiment = bullish_count / (bullish_count + bearish_count)
            else:
                sentiment = 0.5
            
            # Weight by engagement (likes, retweets, etc.)
            engagement = post.get('engagement', 1)
            engagement_weight = min(np.log(engagement + 1) / 10, 2.0)
            
            sentiments.append(sentiment * engagement_weight)
        
        # Weighted average
        return np.mean(sentiments) if sentiments else 0.5
    
    def _analyze_economic_calendar(self, events: List[Dict]) -> float:
        """Analyze economic calendar impact"""
        if not events:
            return 0.5
        
        impacts = []
        
        for event in events:
            event_name = event.get('name', '')
            forecast = event.get('forecast', 0)
            previous = event.get('previous', 0)
            actual = event.get('actual', None)
            
            # Check if high impact event
            is_high_impact = any(keyword in event_name 
                                for keyword in self.high_impact_events)
            
            if actual is not None:
                # Event occurred, analyze result
                if actual > forecast:
                    impact = 0.7  # Bullish
                elif actual < forecast:
                    impact = 0.3  # Bearish
                else:
                    impact = 0.5  # Neutral
            else:
                # Upcoming event, analyze forecast
                if forecast > previous:
                    impact = 0.6  # Slightly bullish
                elif forecast < previous:
                    impact = 0.4  # Slightly bearish
                else:
                    impact = 0.5  # Neutral
            
            # Weight by impact level
            weight = 2.0 if is_high_impact else 1.0
            impacts.append(impact * weight)
        
        # Weighted average
        return np.mean(impacts) if impacts else 0.5
    
    def _calculate_recency_weight(self, pub_date: datetime) -> float:
        """Calculate weight based on recency"""
        now = datetime.now()
        hours_ago = (now - pub_date).total_seconds() / 3600
        
        # Exponential decay with half-life of 24 hours
        weight = np.exp(-hours_ago / 24)
        
        return weight
    
    def _calculate_sentiment_strength(self, news: float, social: float, 
                                     economic: float) -> float:
        """Calculate overall sentiment strength"""
        # Strength is high when all sources agree
        sentiments = [news, social, economic]
        mean_sentiment = np.mean(sentiments)
        
        # Calculate variance (low variance = high agreement)
        variance = np.var(sentiments)
        agreement = 1 / (1 + variance * 10)
        
        # Strength is combination of extreme sentiment and agreement
        extremeness = abs(mean_sentiment - 0.5) * 2
        strength = (extremeness + agreement) / 2
        
        return float(strength)
    
    def _get_neutral_signal(self) -> Dict:
        """Return neutral signal"""
        return {
            'signal': 'NEUTRAL',
            'confidence': 0.0,
            'composite_sentiment': 0.5,
            'news_sentiment': 0.5,
            'social_sentiment': 0.5,
            'economic_impact': 0.5,
            'sentiment_strength': 0.0,
        }


if __name__ == "__main__":
    print("📰 Testing Sentiment Analyzer...")
    
    # Create sample data
    news_data = [
        {
            'title': 'EUR/USD rallies on strong economic data',
            'content': 'The euro surged today following positive GDP numbers',
            'published_date': datetime.now() - timedelta(hours=2)
        },
        {
            'title': 'Dollar weakens amid trade concerns',
            'content': 'USD falls as investors grow pessimistic about trade',
            'published_date': datetime.now() - timedelta(hours=5)
        }
    ]
    
    social_data = [
        {'text': 'EURUSD looking bullish! Strong buy signal!', 'engagement': 150},
        {'text': 'Bearish on USD, expecting further decline', 'engagement': 80},
    ]
    
    economic_calendar = [
        {'name': 'NFP', 'forecast': 200000, 'previous': 180000, 'actual': 210000},
        {'name': 'GDP', 'forecast': 2.5, 'previous': 2.3, 'actual': None},
    ]
    
    analyzer = SentimentAnalyzer()
    result = analyzer.analyze_sentiment('EURUSD', news_data, social_data, economic_calendar)
    
    print(f"\n📊 Sentiment Analysis:")
    print(f"Signal: {result['signal']}")
    print(f"Confidence: {result['confidence']:.1f}%")
    print(f"Composite Sentiment: {result['composite_sentiment']:.2f}")
    print(f"\nBreakdown:")
    print(f"  - News: {result['news_sentiment']:.2f}")
    print(f"  - Social: {result['social_sentiment']:.2f}")
    print(f"  - Economic: {result['economic_impact']:.2f}")
    print(f"  - Strength: {result['sentiment_strength']:.2f}")
    
    print(f"\n✅ Sentiment Analyzer test complete!")
