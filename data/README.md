# APEX PREDATOR - Data Directory

This directory stores all data used by the trading system.

## Directory Structure

```
data/
├── historical/         # Historical price data
├── sentiment/          # News and sentiment data
└── performance/        # Trading performance records
```

## Data Files

### Historical Data
- `EURUSD_H1.csv`: EURUSD hourly data
- `GBPUSD_H1.csv`: GBPUSD hourly data
- `USDJPY_H1.csv`: USDJPY hourly data
- `*_M15.csv`: 15-minute data for all pairs
- `*_D1.csv`: Daily data for all pairs

### Sentiment Data
- `news_data.json`: Financial news articles
- `social_sentiment.json`: Social media sentiment scores
- `economic_calendar.json`: Economic events and forecasts

### Performance Data
- `performance_data.json`: Complete trade history
- `daily_stats.json`: Daily performance metrics
- `strategy_performance.json`: Individual strategy results

## Data Format

### Historical Price Data (CSV)
```csv
timestamp,open,high,low,close,volume
2025-01-01 00:00:00,1.1234,1.1250,1.1220,1.1245,1500
```

### Trade History (JSON)
```json
{
  "timestamp": "2025-01-01T10:30:00",
  "symbol": "EURUSD",
  "type": "BUY",
  "volume": 0.10,
  "open_price": 1.1234,
  "close_price": 1.1250,
  "profit": 16.00,
  "strategy": "quantum"
}
```

## Data Management

### Automatic Updates
- Historical data fetched from MT5 on startup
- Sentiment data updated hourly
- Performance data updated after each trade

### Storage Limits
- Historical: Last 2 years per symbol
- Sentiment: Last 30 days
- Performance: Complete history (unlimited)

### Backup
- Daily backup to `data/backups/`
- Monthly archive to compressed files
- Cloud sync (optional)
