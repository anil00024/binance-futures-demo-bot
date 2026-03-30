# Binance Futures Demo Trading Bot

A Python CLI bot to place MARKET and LIMIT orders on Binance Futures Demo/Testnet.

## Features
- Market orders
- Limit orders
- BUY / SELL support
- CLI interface
- Input validation
- Logging
- Exception handling
- Demo Futures API integration

## Setup
```bash
py -m pip install -r requirements.txt
```

## Configure
Add your keys in `.env`

```env
BINANCE_API_KEY=your_key
BINANCE_API_SECRET=your_secret
```

## Run Market Order
```bash
py cli.py --symbol BTCUSDT --side BUY --order_type MARKET --quantity 0.002
```

## Run Limit Order
```bash
py cli.py --symbol BTCUSDT --side SELL --order_type LIMIT --quantity 0.002 --price 65000
```