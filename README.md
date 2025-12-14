# Binance Futures Trading Bot - Testnet

A professional trading bot for Binance Futures Testnet with support for multiple order types, comprehensive logging, and an interactive CLI interface.

## 🚀 Features

### Core Features
- ✅ **Market Orders** - Execute instant buy/sell orders at current market price
- ✅ **Limit Orders** - Place orders at specific price levels
- ✅ **Stop-Limit Orders** - Advanced conditional orders (BONUS FEATURE)
- ✅ **Order Management** - View, cancel, and track order status
- ✅ **Account Information** - Check balances and positions
- ✅ **Real-time Pricing** - Get current market prices
- ✅ **Comprehensive Logging** - All API requests, responses, and errors logged
- ✅ **Input Validation** - Robust validation for all user inputs
- ✅ **Error Handling** - Graceful handling of API and network errors

### Interface
- 🎨 **Colorized CLI** - User-friendly command-line interface with color-coded output
- 🛡️ **Safe Execution** - Confirmation prompts for all orders
- 📊 **Detailed Output** - Clear display of order details and execution status

## 📋 Requirements

- Python 3.7 or higher
- Binance Futures Testnet account
- API credentials from Binance Testnet

## 🔧 Installation

### 1. Clone or download this repository

```bash
cd "c:\Users\kaush\OneDrive\Documents\trading bot"
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Get Binance Testnet credentials

1. Visit [Binance Futures Testnet](https://testnet.binancefuture.com)
2. Register/login with your GitHub or Google account
3. Navigate to API Key section
4. Generate new API Key and Secret
5. Save your credentials securely

### 4. Configure the bot

1. Copy the example environment file:
   ```bash
   copy .env.example .env
   ```

2. Edit `.env` file and add your credentials:
   ```
   BINANCE_API_KEY=your_actual_api_key_here
   BINANCE_API_SECRET=your_actual_api_secret_here
   ```

## 🎮 Usage

### Start the bot

```bash
python main.py
```

### Main Menu Options

```
[1]  Place Market Order          - Execute instant buy/sell at market price
[2]  Place Limit Order           - Set your desired price for execution
[3]  Place Stop-Limit Order      - Advanced conditional orders (BONUS)
[4]  View Open Orders            - See all pending orders
[5]  Cancel Order                - Cancel a specific order
[6]  Check Order Status          - Get detailed order information
[7]  View Account Balance        - Check your USDT balance
[8]  View Positions              - See your open positions
[9]  Get Current Price           - Check real-time market price
[0]  Exit                        - Quit the application
```

## 📝 Examples

### Example 1: Place a Market Order

```
1. Select option [1] from menu
2. Enter trading pair: BTCUSDT
3. Current price will be displayed
4. Enter side: BUY
5. Enter quantity: 0.001
6. Confirm with 'yes'
7. Order executes instantly
```

### Example 2: Place a Limit Order

```
1. Select option [2] from menu
2. Enter trading pair: ETHUSDT
3. Current price will be displayed
4. Enter side: SELL
5. Enter quantity: 0.01
6. Enter limit price: 2500
7. Confirm with 'yes'
8. Order is placed and waits for price to reach 2500
```

### Example 3: Place a Stop-Limit Order (BONUS)

```
1. Select option [3] from menu
2. Enter trading pair: BTCUSDT
3. Current price will be displayed
4. Enter side: SELL
5. Enter quantity: 0.001
6. Enter stop price: 42000 (trigger price)
7. Enter limit price: 41900 (execution price)
8. Confirm with 'yes'
9. Order activates when price hits 42000, then sells at 41900 or better
```

## 📂 Project Structure

```
trading bot/
├── main.py              # CLI entry point and user interface
├── trading_bot.py       # Core bot implementation with order functions
├── config.py            # Configuration management
├── logger_config.py     # Logging setup
├── requirements.txt     # Python dependencies
├── .env                 # Your API credentials (create from .env.example)
├── .env.example         # Template for environment variables
├── .gitignore           # Git ignore rules
├── README.md            # This file
└── trading_bot.log      # Generated log file (created automatically)
```

## 📊 Logging

All operations are logged to two destinations:

1. **Console Output** - User-friendly messages with color coding
2. **Log File** (`trading_bot.log`) - Detailed technical logs including:
   - API requests and responses
   - Order details and execution status
   - Error messages and stack traces
   - Account operations

### Log Format

```
2025-12-13 10:15:30 - TradingBot - INFO - Placing MARKET BUY order for 0.001 BTCUSDT
2025-12-13 10:15:31 - TradingBot - INFO - ✓ Market order executed successfully
2025-12-13 10:15:31 - TradingBot - INFO - Order ID: 123456789
2025-12-13 10:15:31 - TradingBot - INFO - Status: FILLED
```

## 🛡️ Error Handling

The bot includes comprehensive error handling for:

- **API Errors** - Invalid requests, insufficient balance, etc.
- **Network Errors** - Connection issues, timeouts
- **Input Validation** - Invalid symbols, negative quantities, etc.
- **Configuration Errors** - Missing or invalid API credentials

All errors are:
- Logged to the log file with full details
- Displayed to user with clear, actionable messages
- Gracefully handled without crashing the application

## 🔐 Security Best Practices

1. **Never commit** your `.env` file to version control
2. **Use testnet** credentials only (not production API keys)
3. **Restrict API permissions** - Enable only Futures trading permissions
4. **Keep credentials secure** - Don't share your API keys
5. **Use IP restrictions** on Binance API settings if possible

## 📈 Supported Trading Pairs

The bot supports all trading pairs available on Binance Futures Testnet, including:

- BTCUSDT (Bitcoin/USDT)
- ETHUSDT (Ethereum/USDT)
- BNBUSDT (BNB/USDT)
- And many more...

Use uppercase format when entering symbols (e.g., BTCUSDT)

## 🎯 Order Types Explained

### Market Order
- Executes immediately at current market price
- Guaranteed execution
- Price may vary slightly from displayed price

### Limit Order
- Executes only at specified price or better
- May not execute if price doesn't reach your limit
- Good for getting specific entry/exit prices

### Stop-Limit Order (Advanced)
- Two-step order: Stop price triggers, then limit order places
- **Stop Price**: When market hits this, limit order activates
- **Limit Price**: The actual execution price
- Useful for automated stop-losses and breakout trades

## 🐛 Troubleshooting

### Bot won't start
- Ensure `.env` file exists and contains valid credentials
- Check that you've installed all requirements: `pip install -r requirements.txt`
- Verify Python version: `python --version` (should be 3.7+)

### Orders failing
- Check your testnet account has sufficient balance
- Verify the trading pair symbol is correct (use uppercase)
- Ensure quantity meets minimum requirements for the symbol
- Check the log file for detailed error messages

### Connection errors
- Verify your internet connection
- Confirm testnet API is accessible: https://testnet.binancefuture.com
- Check if your IP is blocked (unlikely on testnet)

### API errors
- Verify API credentials are correct
- Ensure API key has Futures trading permissions enabled
- Check if API key is for testnet (not production)

## 📦 Dependencies

- **python-binance** (1.0.19) - Official Binance API wrapper
- **python-dotenv** (1.0.0) - Environment variable management
- **colorama** (0.4.6) - Cross-platform colored terminal output

## 🎓 Code Quality Features

- **Modular Design** - Separated concerns (bot logic, CLI, config, logging)
- **Type Hints** - Clear function signatures
- **Docstrings** - Comprehensive documentation for all functions
- **Error Handling** - Try-catch blocks with detailed error messages
- **Input Validation** - Robust validation for all user inputs
- **Logging** - Structured logging at multiple levels
- **Configuration** - Externalized configuration via environment variables

## 📧 Submission

When submitting this assignment:

1. **GitHub Repository** - Upload your code to GitHub
2. **Include Log Files** - Attach `trading_bot.log` showing successful executions
3. **README** - This file demonstrates features and usage
4. **Email to**:
   - saami@bajarangs.com
   - nagasai@bajarangs.com
   - chetan@bajarangs.com
   - CC: sonika@primetrade.ai
5. **Subject**: "Junior Python Developer – Crypto Trading Bot"

## 🏆 Bonus Features Implemented

✅ **Stop-Limit Orders** - Advanced conditional order type
✅ **Enhanced CLI** - Colorized, user-friendly interface with menus
✅ **Real-time Price Display** - Shows current price before placing orders
✅ **Order Confirmation** - Safety prompt before executing orders
✅ **Position Tracking** - View open positions with PnL
✅ **Comprehensive Error Messages** - Clear, actionable error information

## 📄 License

This project is created as part of a hiring assignment for a Junior Python Developer position.

## 🙏 Acknowledgments

- Binance for providing the Futures Testnet API
- Python-binance library maintainers

---

**Note**: This bot is designed for **TESTNET ONLY**. Never use testnet credentials or this exact code in production without proper security review and risk management implementation.

## 🔗 Useful Links

- [Binance Futures Testnet](https://testnet.binancefuture.com)
- [Binance API Documentation](https://binance-docs.github.io/apidocs/futures/en/)
- [Python-Binance Documentation](https://python-binance.readthedocs.io/)

---

**Built with ❤️ for the Junior Python Developer position at Bajarangs/PrimeTrade**
#   T r a d i n g - b o t  
 