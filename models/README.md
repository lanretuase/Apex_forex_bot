# APEX PREDATOR - Models Directory

This directory stores trained machine learning models for the trading system.

## Directory Structure

```
models/
├── a3c_agent/          # A3C Reinforcement Learning agents
├── transformer/        # Transformer deep learning models
└── ensemble/           # Ensemble ML models
```

## Model Files

### A3C Agent Models
- `scalping_agent.pkl`: Scalping strategy RL agent
- `swing_agent.pkl`: Swing trading RL agent
- `arbitrage_agent.pkl`: Statistical arbitrage agent
- `sentiment_agent.pkl`: Sentiment-driven agent

### Transformer Models
- `transformer_weights.h5`: Trained transformer weights
- `attention_layers.pkl`: Attention mechanism parameters
- `encoder_state.pkl`: Encoder state dictionary

### Ensemble Models
- `xgboost_ensemble.pkl`: XGBoost model ensemble
- `random_forest.pkl`: Random forest classifier
- `lightgbm_model.pkl`: LightGBM gradient boosting

## Training

Models are trained using historical data and updated periodically:
- **Initial Training**: 6+ months of historical data
- **Retraining Frequency**: Monthly or after significant market regime changes
- **Validation**: Walk-forward analysis with 80/20 train/test split

## Usage

Models are automatically loaded by the strategy engines. Manual loading:

```python
import pickle

# Load A3C agent
with open('models/a3c_agent/scalping_agent.pkl', 'rb') as f:
    agent = pickle.load(f)

# Use agent
action = agent.get_action(state)
```

## Model Performance Tracking

Each model maintains performance metrics:
- Prediction accuracy
- Sharpe ratio
- Win rate
- Average profit per trade

Lower performing models are weighted less in ensemble decisions.
