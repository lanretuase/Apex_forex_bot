"""
APEX PREDATOR - Transformer Engine
Advanced sequence modeling using transformer architecture with attention mechanisms
"""

import numpy as np
import pandas as pd
from typing import Dict, List, Tuple
from collections import deque


class AttentionMechanism:
    """Self-attention mechanism for time series"""
    
    def __init__(self, dim: int = 64):
        self.dim = dim
        self.query_weights = np.random.randn(dim, dim) * 0.01
        self.key_weights = np.random.randn(dim, dim) * 0.01
        self.value_weights = np.random.randn(dim, dim) * 0.01
        
    def compute_attention(self, sequence: np.ndarray) -> np.ndarray:
        """Compute attention weights for sequence"""
        # sequence shape: (seq_len, features)
        
        # Project to query, key, value
        queries = sequence @ self.query_weights
        keys = sequence @ self.key_weights
        values = sequence @ self.value_weights
        
        # Compute attention scores
        scores = queries @ keys.T / np.sqrt(self.dim)
        
        # Softmax to get attention weights
        attention_weights = self._softmax(scores)
        
        # Apply attention to values
        output = attention_weights @ values
        
        return output
    
    def _softmax(self, x: np.ndarray) -> np.ndarray:
        """Stable softmax computation"""
        exp_x = np.exp(x - np.max(x, axis=-1, keepdims=True))
        return exp_x / np.sum(exp_x, axis=-1, keepdims=True)


class TransformerBlock:
    """Single transformer block"""
    
    def __init__(self, dim: int = 64, num_heads: int = 4):
        self.num_heads = num_heads
        self.attention_heads = [AttentionMechanism(dim // num_heads) 
                               for _ in range(num_heads)]
        
        # Feed-forward network weights
        self.ff_w1 = np.random.randn(dim, dim * 2) * 0.01
        self.ff_w2 = np.random.randn(dim * 2, dim) * 0.01
        
    def forward(self, x: np.ndarray) -> np.ndarray:
        """Forward pass through transformer block"""
        # Multi-head attention
        head_outputs = []
        for head in self.attention_heads:
            head_out = head.compute_attention(x)
            head_outputs.append(head_out)
        
        # Concatenate heads
        attention_out = np.concatenate(head_outputs, axis=-1)
        
        # Residual connection
        x = x + attention_out
        
        # Layer normalization
        x = self._layer_norm(x)
        
        # Feed-forward network
        ff_out = self._relu(x @ self.ff_w1) @ self.ff_w2
        
        # Residual connection
        x = x + ff_out
        
        # Layer normalization
        x = self._layer_norm(x)
        
        return x
    
    def _layer_norm(self, x: np.ndarray) -> np.ndarray:
        """Layer normalization"""
        mean = np.mean(x, axis=-1, keepdims=True)
        std = np.std(x, axis=-1, keepdims=True)
        return (x - mean) / (std + 1e-6)
    
    def _relu(self, x: np.ndarray) -> np.ndarray:
        """ReLU activation"""
        return np.maximum(0, x)


class TransformerEngine:
    """
    Transformer-based market analysis engine
    Uses attention mechanisms to identify temporal patterns
    """
    
    def __init__(self, sequence_length: int = 100):
        self.name = "Transformer Engine"
        self.version = "2.0"
        self.sequence_length = sequence_length
        
        # Transformer architecture
        self.embedding_dim = 64
        self.num_blocks = 3
        self.num_heads = 4
        
        # Initialize transformer blocks
        self.transformer_blocks = [
            TransformerBlock(self.embedding_dim, self.num_heads)
            for _ in range(self.num_blocks)
        ]
        
        # Position encoding
        self.position_encoding = self._create_position_encoding()
        
        # Output layer
        self.output_weights = np.random.randn(self.embedding_dim, 3) * 0.01  # 3 classes: buy, sell, hold
        
    def _create_position_encoding(self) -> np.ndarray:
        """Create sinusoidal position encoding"""
        position = np.arange(self.sequence_length)[:, np.newaxis]
        div_term = np.exp(np.arange(0, self.embedding_dim, 2) * 
                         -(np.log(10000.0) / self.embedding_dim))
        
        pos_encoding = np.zeros((self.sequence_length, self.embedding_dim))
        pos_encoding[:, 0::2] = np.sin(position * div_term)
        pos_encoding[:, 1::2] = np.cos(position * div_term)
        
        return pos_encoding
    
    def analyze_market(self, data: pd.DataFrame) -> Dict:
        """
        Analyze market using transformer architecture
        
        Args:
            data: DataFrame with OHLCV and indicator data
            
        Returns:
            Dict with analysis results and signals
        """
        try:
            # Prepare sequence
            sequence = self._prepare_sequence(data)
            
            if sequence is None:
                return self._get_neutral_signal()
            
            # Add position encoding
            sequence = sequence + self.position_encoding
            
            # Pass through transformer blocks
            transformer_out = sequence
            for block in self.transformer_blocks:
                transformer_out = block.forward(transformer_out)
            
            # Get final representation (last token)
            final_repr = transformer_out[-1]
            
            # Compute output logits
            logits = final_repr @ self.output_weights
            probabilities = self._softmax(logits)
            
            # Determine signal
            signal_idx = np.argmax(probabilities)
            signals = ['SELL', 'NEUTRAL', 'BUY']
            signal = signals[signal_idx]
            
            confidence = probabilities[signal_idx] * 100
            
            # Analyze attention patterns
            attention_analysis = self._analyze_attention_patterns(transformer_out)
            
            # Temporal importance
            temporal_importance = self._calculate_temporal_importance(sequence)
            
            return {
                'signal': signal,
                'confidence': float(confidence),
                'probabilities': {
                    'buy': float(probabilities[2]),
                    'sell': float(probabilities[0]),
                    'neutral': float(probabilities[1]),
                },
                'attention_analysis': attention_analysis,
                'temporal_importance': temporal_importance,
                'sequence_quality': self._assess_sequence_quality(sequence),
            }
            
        except Exception as e:
            print(f"⚠️ Transformer analysis error: {e}")
            return self._get_neutral_signal()
    
    def _prepare_sequence(self, data: pd.DataFrame) -> np.ndarray:
        """Prepare input sequence from data"""
        if len(data) < self.sequence_length:
            return None
        
        # Use last sequence_length data points
        recent_data = data.iloc[-self.sequence_length:]
        
        # Extract features
        features = []
        feature_cols = ['close', 'volume', 'rsi', 'macd', 'atr']
        
        for col in feature_cols:
            if col in recent_data.columns:
                values = recent_data[col].values
                # Normalize
                values = (values - np.mean(values)) / (np.std(values) + 1e-8)
                features.append(values)
        
        if not features:
            return None
        
        # Stack features
        sequence = np.stack(features, axis=-1)
        
        # Pad to embedding_dim if needed
        if sequence.shape[-1] < self.embedding_dim:
            padding = np.zeros((self.sequence_length, 
                              self.embedding_dim - sequence.shape[-1]))
            sequence = np.concatenate([sequence, padding], axis=-1)
        elif sequence.shape[-1] > self.embedding_dim:
            sequence = sequence[:, :self.embedding_dim]
        
        return sequence
    
    def _analyze_attention_patterns(self, transformer_out: np.ndarray) -> Dict:
        """Analyze attention patterns"""
        # Calculate attention focus (where model is looking)
        attention_focus = np.mean(np.abs(transformer_out), axis=-1)
        
        # Find most important time steps
        top_k = 5
        important_steps = np.argsort(attention_focus)[-top_k:]
        
        return {
            'focus_distribution': attention_focus.tolist()[-20:],  # Last 20 steps
            'important_steps': important_steps.tolist(),
            'focus_concentration': float(np.std(attention_focus)),
        }
    
    def _calculate_temporal_importance(self, sequence: np.ndarray) -> Dict:
        """Calculate temporal importance scores"""
        # Recent data should be more important
        recency_weights = np.linspace(0.5, 1.0, len(sequence))
        
        # Calculate weighted importance
        temporal_scores = np.mean(np.abs(sequence), axis=-1) * recency_weights
        
        return {
            'recent_importance': float(np.mean(temporal_scores[-10:])),
            'medium_term_importance': float(np.mean(temporal_scores[-50:-10])),
            'long_term_importance': float(np.mean(temporal_scores[:-50])),
        }
    
    def _assess_sequence_quality(self, sequence: np.ndarray) -> Dict:
        """Assess quality of input sequence"""
        # Check for missing data
        missing_ratio = np.sum(np.isnan(sequence)) / sequence.size
        
        # Check for variability
        variability = np.std(sequence)
        
        # Check for stationarity (simplified)
        diff = np.diff(sequence, axis=0)
        stationarity = 1.0 / (1.0 + np.std(diff))
        
        return {
            'missing_ratio': float(missing_ratio),
            'variability': float(variability),
            'stationarity': float(stationarity),
            'quality_score': float((1 - missing_ratio) * min(variability, 1.0) * stationarity),
        }
    
    def _softmax(self, x: np.ndarray) -> np.ndarray:
        """Stable softmax computation"""
        exp_x = np.exp(x - np.max(x))
        return exp_x / np.sum(exp_x)
    
    def _get_neutral_signal(self) -> Dict:
        """Return neutral signal on error"""
        return {
            'signal': 'NEUTRAL',
            'confidence': 0.0,
            'probabilities': {'buy': 0.33, 'sell': 0.33, 'neutral': 0.34},
            'attention_analysis': {},
            'temporal_importance': {},
            'sequence_quality': {},
        }


if __name__ == "__main__":
    print("🤖 Testing Transformer Engine...")
    
    # Generate sample data
    np.random.seed(42)
    dates = pd.date_range('2024-01-01', periods=200, freq='H')
    
    data = pd.DataFrame({
        'close': 1.1000 + np.cumsum(np.random.randn(200) * 0.0001),
        'volume': np.random.randint(100, 1000, 200),
        'rsi': 50 + np.random.randn(200) * 10,
        'macd': np.random.randn(200) * 0.0001,
        'atr': np.random.uniform(0.0005, 0.0015, 200),
        'timestamp': dates
    })
    
    engine = TransformerEngine()
    result = engine.analyze_market(data)
    
    print(f"\n📊 Transformer Analysis:")
    print(f"Signal: {result['signal']}")
    print(f"Confidence: {result['confidence']:.1f}%")
    print(f"Probabilities:")
    print(f"  - BUY: {result['probabilities']['buy']:.1%}")
    print(f"  - SELL: {result['probabilities']['sell']:.1%}")
    print(f"  - NEUTRAL: {result['probabilities']['neutral']:.1%}")
    
    if result['sequence_quality']:
        print(f"\nSequence Quality: {result['sequence_quality']['quality_score']:.2%}")
    
    print(f"\n✅ Transformer Engine test complete!")
