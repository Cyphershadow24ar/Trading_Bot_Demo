# Binance Futures Testnet Trading Bot

A simplified Python command-line application to place Market and Limit orders on the Binance Futures Testnet (USDT-M) using the `python-binance` library.

## Setup and Installation

1. **Clone the repository** (if applicable) and navigate to the project directory.

2. **Create a virtual environment:**
   ```bash
   # Windows
   python -m venv venv
   venv\Scripts\activate

   # macOS/Linux
   python3 -m venv venv
   source venv/bin/activate
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Configure your `.env` file:**
   Create a file named `.env` in the root directory and add your Binance Testnet credentials:
   ```env
   BINANCE_API_KEY=your_testnet_api_key
   BINANCE_API_SECRET=your_testnet_api_secret
   ```

## How to Run

Use the CLI to place trades. Here are copy-pasteable examples.

### Place a Market Order
```bash
python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.01
```

### Place a Limit Order
```bash
python cli.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.01 --price 95000.50
```

## Architectural Assumptions
- **Demo Sandbox Over Mainnet**: The script is hardcoded to route all `FUTURES_URL` requests to `https://demo-fapi.binance.com/fapi`. This strictly prevents accidental mainnet executions.
- **USDT-M Focus**: The bot strictly focuses on USDT-Margined futures endpoints.
- **Simplified CLI Strategy**: The `click` library ensures type coercion (e.g., choice validation) before executing the business logic, but strict numerical/string validation is explicitly handled downstream in `bot/validators.py`.
- **Stateless Operation**: Order execution acts on a shoot-and-forget basis. Follow-up state checks or local database persistence are intentionally excluded to keep the footprint light and focused on placing orders.
