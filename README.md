# Binance Futures Testnet Trading Bot

## Setup

1. Create a Binance Futures Testnet account.
2. Generate API credentials.
3. Copy `.env.example` to `.env` and add your credentials.
4. Install dependencies:

```bash
pip install -r requirements.txt
```

## Run Examples

Market Order:

```bash
python cli.py --symbol BTCUSDT --side BUY --order-type MARKET --quantity 0.001
```

Limit Order:

```bash
python cli.py --symbol BTCUSDT --side SELL --order-type LIMIT --quantity 0.001 --price 120000
```
