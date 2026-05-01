# Binance Trade CLI

CLI tool for placing orders on Binance (testnet).

## Setup

1. Install dependencies:
   ```
   pip install python-binance python-dotenv
   ```

2. Create `.env` file:
   ```
   API_KEY=your_key
   API_SECRET=your_secret
   ```

3. Get testnet credentials from https://testnet.binance.vision

## Usage

```
python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001
```

### Arguments

- `--symbol` (required) -> Trading pair (e.g., BTCUSDT)
- `--side` (required) -> BUY or SELL
- `--type` (required) -> MARKET or LIMIT
- `--quantity` (required) -> Order size
- `--price` (optional) -> Price for LIMIT orders

## Examples

Market buy:
```
python cli.py --symbol ETHUSDT --side BUY --type MARKET --quantity 1.0
```

Limit sell:
```
python cli.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.5 --price 50000
```

## Logs

All orders are logged to `trading_bot.log`
