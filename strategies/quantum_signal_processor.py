"""
APEX PREDATOR - Quantum Signal Processor
Advanced multi-dimensional market analysis using quantum-inspired algorithms
"""

import numpy as np
from scipy import signal, fft
from scipy.stats import entropy
import pandas as pd
from typing import Dict, Tuple, List


class QuantumSignalProcessor:
    """
    Quantum-inspired signal processing for market analysis
    Uses Fourier transforms, wavelet analysis, and fractal dimensions
    """
    
    def __init__(self):
        self.name = "Quantum Signal Processor"
        self.version = "2.0"
        self.lookback_period = 500
        
    def analyze_market(self, data: pd.DataFrame) -> Dict:
        """
        Comprehensive quantum analysis of market data
        
        Args:
            data: DataFrame with OHLCV data
            
        Returns:
            Dict with analysis results and signals
        """
        try:
            close_prices = data['close'].values
            
            # Perform multi-dimensional analysis
            fourier_analysis = self._fourier_transform_analysis(close_prices)
            wavelet_analysis = self._wavelet_analysis(close_prices)
            fractal_dimension = self._calculate_fractal_dimension(close_prices)
            phase_space = self._phase_space_reconstruction(close_prices)
            quantum_coherence = self._quantum_coherence_measure(close_prices)
            entropy_measure = self._calculate_entropy(close_prices)
            
            # Generate composite signal
            signal_strength = self._calculate_signal_strength(
                fourier_analysis,
                wavelet_analysis,
                fractal_dimension,
                phase_space,
                quantum_coherence,
                entropy_measure
            )
            
            direction = self._determine_direction(
                fourier_analysis,
                wavelet_analysis,
                phase_space
            )
            
            confidence = self._calculate_confidence(
                signal_strength,
                quantum_coherence,
                entropy_measure
            )
            
            return {
                'signal': direction,
                'strength': signal_strength,
                'confidence': confidence,
                'fourier': fourier_analysis,
                'wavelet': wavelet_analysis,
                'fractal_dim': fractal_dimension,
                'phase_space': phase_space,
                'coherence': quantum_coherence,
                'entropy': entropy_measure,
            }
            
        except Exception as e:
            print(f"⚠️ Quantum analysis error: {e}")
            return self._get_neutral_signal()
    
    def _fourier_transform_analysis(self, prices: np.ndarray) -> Dict:
        """Analyze frequency components using FFT"""
        # Detrend the data
        detrended = signal.detrend(prices)
        
        # Apply FFT
        fft_vals = fft.fft(detrended)
        power_spectrum = np.abs(fft_vals) ** 2
        frequencies = fft.fftfreq(len(prices))
        
        # Find dominant frequencies
        positive_freq_idx = frequencies > 0
        dominant_freq_idx = np.argmax(power_spectrum[positive_freq_idx])
        dominant_frequency = frequencies[positive_freq_idx][dominant_freq_idx]
        dominant_power = power_spectrum[positive_freq_idx][dominant_freq_idx]
        
        # Calculate cycle strength
        total_power = np.sum(power_spectrum[positive_freq_idx])
        cycle_strength = dominant_power / total_power if total_power > 0 else 0
        
        return {
            'dominant_frequency': float(dominant_frequency),
            'dominant_power': float(dominant_power),
            'cycle_strength': float(cycle_strength),
            'market_phase': self._determine_market_phase(fft_vals, frequencies),
        }
    
    def _wavelet_analysis(self, prices: np.ndarray) -> Dict:
        """Analyze market using wavelet transforms"""
        # Calculate differences for wavelet analysis
        returns = np.diff(prices) / prices[:-1]
        
        # Simple wavelet approximation using moving averages
        scales = [2, 4, 8, 16, 32]
        wavelet_coeffs = []
        
        for scale in scales:
            if len(returns) >= scale:
                coeff = np.convolve(returns, np.ones(scale)/scale, mode='valid')
                wavelet_coeffs.append(np.mean(np.abs(coeff)))
            else:
                wavelet_coeffs.append(0)
        
        # Analyze multi-scale trend
        trend_strength = np.mean(wavelet_coeffs)
        scale_consistency = 1 - np.std(wavelet_coeffs) / (np.mean(wavelet_coeffs) + 1e-10)
        
        return {
            'trend_strength': float(trend_strength),
            'scale_consistency': float(scale_consistency),
            'dominant_scale': int(scales[np.argmax(wavelet_coeffs)]),
            'multi_scale_signal': float(np.sign(wavelet_coeffs[-1])),
        }
    
    def _calculate_fractal_dimension(self, prices: np.ndarray) -> float:
        """Calculate Hurst exponent / fractal dimension"""
        if len(prices) < 20:
            return 0.5
            
        # Calculate log returns
        returns = np.diff(np.log(prices))
        
        # Calculate R/S statistic
        lags = range(2, min(100, len(returns) // 2))
        tau = []
        
        for lag in lags:
            # Calculate standard deviation for each lag
            std = np.std(returns[:lag])
            if std > 0:
                # Calculate range
                cumsum = np.cumsum(returns[:lag] - np.mean(returns[:lag]))
                R = np.max(cumsum) - np.min(cumsum)
                # Calculate rescaled range
                rs = R / std
                tau.append(rs)
            else:
                tau.append(0)
        
        # Fit line to log-log plot
        if len(tau) > 0:
            tau = np.array(tau)
            valid_idx = tau > 0
            if np.sum(valid_idx) > 1:
                log_lags = np.log(np.array(lags)[valid_idx])
                log_tau = np.log(tau[valid_idx])
                hurst = np.polyfit(log_lags, log_tau, 1)[0]
                return float(np.clip(hurst, 0, 1))
        
        return 0.5
    
    def _phase_space_reconstruction(self, prices: np.ndarray) -> Dict:
        """Reconstruct phase space for chaotic analysis"""
        if len(prices) < 3:
            return {'trajectory': 'neutral', 'stability': 0.5}
            
        # Create time-delayed embedding
        embedding_dim = 3
        delay = 1
        
        embedded = []
        for i in range(len(prices) - (embedding_dim - 1) * delay):
            point = [prices[i + j * delay] for j in range(embedding_dim)]
            embedded.append(point)
        
        embedded = np.array(embedded)
        
        if len(embedded) < 2:
            return {'trajectory': 'neutral', 'stability': 0.5}
        
        # Analyze trajectory
        trajectory = embedded[-10:] if len(embedded) >= 10 else embedded
        trajectory_direction = np.mean(np.diff(trajectory, axis=0), axis=0)
        
        # Calculate stability (inverse of trajectory variance)
        stability = 1 / (1 + np.std(trajectory))
        
        return {
            'trajectory': 'bullish' if trajectory_direction[0] > 0 else 'bearish',
            'stability': float(stability),
            'dimension': float(np.linalg.norm(trajectory_direction)),
        }
    
    def _quantum_coherence_measure(self, prices: np.ndarray) -> float:
        """Calculate quantum coherence (market predictability)"""
        if len(prices) < 10:
            return 0.5
            
        # Calculate autocorrelation as coherence measure
        returns = np.diff(prices) / prices[:-1]
        
        lags = range(1, min(20, len(returns) // 2))
        correlations = []
        
        for lag in lags:
            if len(returns) > lag:
                corr = np.corrcoef(returns[:-lag], returns[lag:])[0, 1]
                if not np.isnan(corr):
                    correlations.append(abs(corr))
        
        coherence = np.mean(correlations) if correlations else 0.5
        return float(np.clip(coherence, 0, 1))
    
    def _calculate_entropy(self, prices: np.ndarray) -> float:
        """Calculate market entropy (disorder measure)"""
        if len(prices) < 10:
            return 0.5
            
        # Calculate return distribution entropy
        returns = np.diff(prices) / prices[:-1]
        
        # Create histogram
        hist, _ = np.histogram(returns, bins=20, density=True)
        hist = hist / np.sum(hist)  # Normalize
        
        # Calculate entropy
        ent = entropy(hist + 1e-10)  # Add small value to avoid log(0)
        
        # Normalize to [0, 1]
        max_entropy = np.log(20)  # Maximum entropy for 20 bins
        normalized_entropy = ent / max_entropy
        
        return float(np.clip(normalized_entropy, 0, 1))
    
    def _calculate_signal_strength(self, fourier, wavelet, fractal, 
                                   phase_space, coherence, entropy_val) -> float:
        """Calculate composite signal strength"""
        # Weighted combination of all factors
        weights = {
            'fourier': 0.25,
            'wavelet': 0.25,
            'fractal': 0.15,
            'phase_space': 0.15,
            'coherence': 0.10,
            'entropy': 0.10,
        }
        
        strength = (
            weights['fourier'] * fourier['cycle_strength'] +
            weights['wavelet'] * wavelet['trend_strength'] +
            weights['fractal'] * abs(fractal - 0.5) * 2 +  # Distance from random walk
            weights['phase_space'] * phase_space['stability'] +
            weights['coherence'] * coherence +
            weights['entropy'] * (1 - entropy_val)  # Low entropy = high order
        )
        
        return float(np.clip(strength, 0, 1))
    
    def _determine_direction(self, fourier, wavelet, phase_space) -> str:
        """Determine market direction"""
        # Combine multiple signals
        fourier_signal = 1 if fourier['market_phase'] == 'bullish' else -1
        wavelet_signal = wavelet['multi_scale_signal']
        phase_signal = 1 if phase_space['trajectory'] == 'bullish' else -1
        
        composite = fourier_signal + wavelet_signal + phase_signal
        
        if composite > 0:
            return 'BUY'
        elif composite < 0:
            return 'SELL'
        else:
            return 'NEUTRAL'
    
    def _determine_market_phase(self, fft_vals, frequencies) -> str:
        """Determine current market phase from FFT"""
        # Analyze phase of dominant frequency
        positive_freq_idx = frequencies > 0
        dominant_idx = np.argmax(np.abs(fft_vals[positive_freq_idx]))
        phase = np.angle(fft_vals[positive_freq_idx][dominant_idx])
        
        # Determine phase based on angle
        if -np.pi/2 < phase < np.pi/2:
            return 'bullish'
        else:
            return 'bearish'
    
    def _calculate_confidence(self, strength, coherence, entropy_val) -> float:
        """Calculate signal confidence"""
        # High confidence when:
        # - Strong signal
        # - High coherence (predictable market)
        # - Low entropy (ordered market)
        
        confidence = (
            0.4 * strength +
            0.3 * coherence +
            0.3 * (1 - entropy_val)
        )
        
        return float(np.clip(confidence * 100, 0, 100))
    
    def _get_neutral_signal(self) -> Dict:
        """Return neutral signal on error"""
        return {
            'signal': 'NEUTRAL',
            'strength': 0.0,
            'confidence': 0.0,
            'fourier': {},
            'wavelet': {},
            'fractal_dim': 0.5,
            'phase_space': {},
            'coherence': 0.5,
            'entropy': 0.5,
        }


if __name__ == "__main__":
    # Test quantum processor
    print("🔬 Testing Quantum Signal Processor...")
    
    # Generate sample data
    np.random.seed(42)
    dates = pd.date_range('2024-01-01', periods=500, freq='H')
    close = 1.1000 + np.cumsum(np.random.randn(500) * 0.0001)
    
    data = pd.DataFrame({
        'close': close,
        'timestamp': dates
    })
    
    processor = QuantumSignalProcessor()
    result = processor.analyze_market(data)
    
    print(f"\n📊 Analysis Results:")
    print(f"Signal: {result['signal']}")
    print(f"Strength: {result['strength']:.2%}")
    print(f"Confidence: {result['confidence']:.1f}%")
    print(f"Fractal Dimension: {result['fractal_dim']:.3f}")
    print(f"Quantum Coherence: {result['coherence']:.3f}")
    print(f"Market Entropy: {result['entropy']:.3f}")
    print(f"\n✅ Quantum Signal Processor test complete!")
