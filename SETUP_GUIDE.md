# 🚀 COMPLETE SETUP & USAGE GUIDE

## Table of Contents
1. [Quick Setup (5 minutes)](#quick-setup)
2. [Detailed Installation](#detailed-installation)
3. [First Time Use](#first-time-use)
4. [Common Issues](#common-issues)
5. [Usage Examples](#usage-examples)

---

## Quick Setup

### For Windows Users (Easiest Method):
```bash
# 1. Double-click: install.bat
# 2. Follow the prompts
# 3. Edit .env with your API credentials
# 4. Double-click: run_bot.bat
```

### Manual Setup (All Platforms):
```bash
# 1. Install dependencies
pip install -r requirements.txt

# 2. Create .env file
copy .env.example .env  # Windows
# or
cp .env.example .env    # Mac/Linux

# 3. Edit .env with your credentials
# 4. Verify setup
python setup_test.py

# 5. Run the bot
python main.py
```

---

## Detailed Installation

### Step 1: Get Binance Testnet Account

1. **Visit Testnet**
   - Go to: https://testnet.binancefuture.com
   - Click "Login"
   - Use GitHub or Google account

2. **Get Test Funds**
   - You should automatically receive 10,000 test USDT
   - If not, look for "Get Test Funds" button

3. **Generate API Keys**
   - Click your profile icon (top right)
   - Click "API Key"
   - Click "Generate API Key"
   - **IMPORTANT**: Copy both the API Key and Secret immediately
   - The Secret will not be shown again!

4. **API Permissions**
   - Ensure "Enable Futures" is checked
   - Other permissions can be disabled for safety

### Step 2: Install Python Dependencies

```bash
# Verify Python version (must be 3.7+)
python --version

# Install required packages
pip install -r requirements.txt

# Verify installation
pip list | grep binance
pip list | grep dotenv
pip list | grep colorama
```

### Step 3: Configure the Bot

1. **Create .env file**
   ```bash
   # Windows
   copy .env.example .env
   
   # Mac/Linux
   cp .env.example .env
   ```

2. **Edit .env file**
   - Open .env in any text editor
   - Replace placeholders with your actual credentials:
   
   ```
   BINANCE_API_KEY=your_actual_key_from_testnet
   BINANCE_API_SECRET=your_actual_secret_from_testnet
   ```

3. **Save and close**

### Step 4: Verify Setup

```bash
python setup_test.py
```

You should see:
```
✓ Python version: 3.x.x
✓ python-binance installed
✓ python-dotenv installed
✓ colorama installed
✓ .env file found
✓ API credentials configured
✓ API connection successful
✓ Account accessible
✓ ALL CHECKS PASSED!
```

---

## First Time Use

### Starting the Bot

```bash
# Method 1: Direct
python main.py

# Method 2: Using batch file (Windows)
run_bot.bat
```

### Understanding the Interface

```
============================================================
    BINANCE FUTURES TRADING BOT - TESTNET
============================================================

────────────────────────────────────────────────────────────
MAIN MENU
────────────────────────────────────────────────────────────
[1]  Place Market Order       → Instant execution
[2]  Place Limit Order        → Set your price
[3]  Place Stop-Limit Order   → Advanced (BONUS)
[4]  View Open Orders         → See pending orders
[5]  Cancel Order             → Cancel specific order
[6]  Check Order Status       → Get order details
[7]  View Account Balance     → Check your USDT
[8]  View Positions           → See open positions
[9]  Get Current Price        → Market price lookup
[0]  Exit                     → Quit application
────────────────────────────────────────────────────────────
```

### Your First Trade

1. **Check current price** (Option 9)
   ```
   Enter trading pair: BTCUSDT
   Current BTCUSDT price: 43250.50
   ```

2. **Check your balance** (Option 7)
   ```
   Total Balance: 10000.00 USDT
   Available Balance: 10000.00 USDT
   ```

3. **Place a small test order** (Option 1)
   ```
   Enter trading pair: BTCUSDT
   Current price: 43250.50
   Enter side: BUY
   Enter quantity: 0.001
   
   Confirm BUY 0.001 BTCUSDT at MARKET price?
   Type 'yes' to confirm: yes
   
   ✓ ORDER EXECUTED SUCCESSFULLY
   Order ID: 123456789
   Status: FILLED
   ```

4. **View your position** (Option 8)
   ```
   Symbol: BTCUSDT
   Amount: 0.001
   Entry Price: 43250.50
   Unrealized PnL: 0.00
   ```

---

## Common Issues

### Issue 1: "API credentials not found"

**Solution:**
```bash
# 1. Check if .env file exists
dir .env  # Windows
ls -la .env  # Mac/Linux

# 2. If not, create it
copy .env.example .env

# 3. Edit with your credentials
notepad .env  # Windows
nano .env     # Mac/Linux
```

### Issue 2: "Import binance could not be resolved"

**Solution:**
```bash
# Install dependencies
pip install -r requirements.txt

# If still failing, try installing individually
pip install python-binance
pip install python-dotenv
pip install colorama
```

### Issue 3: "Connection failed"

**Possible causes and solutions:**

1. **Wrong API credentials**
   - Verify your API key and secret in .env
   - Make sure you copied them correctly
   - No extra spaces or quotes

2. **Using production keys instead of testnet**
   - Keys must be from testnet.binancefuture.com
   - NOT from www.binance.com

3. **Network issues**
   - Check internet connection
   - Try accessing https://testnet.binancefuture.com in browser

4. **API permissions**
   - Ensure "Enable Futures" is checked in API settings

### Issue 4: "Order failed - Insufficient balance"

**Solution:**
```bash
# Check your balance first (Option 7)
# You need enough USDT to:
# - Buy: quantity × price
# - Sell: Must have the asset in your account
```

### Issue 5: "Invalid symbol"

**Solution:**
- Use uppercase: BTCUSDT not btcusdt
- Check symbol exists on Binance Futures
- Common symbols: BTCUSDT, ETHUSDT, BNBUSDT

---

## Usage Examples

### Example 1: Buy Bitcoin with Market Order

```
Menu: [1] Place Market Order

Trading pair: BTCUSDT
Current price: 43000.00
Side: BUY
Quantity: 0.001

Result: Order filled at ~43000.00
Cost: ~43.00 USDT
```

### Example 2: Sell Ethereum with Limit Order

```
Menu: [2] Place Limit Order

Trading pair: ETHUSDT
Current price: 2300.00
Side: SELL
Quantity: 0.01
Limit price: 2350.00

Result: Order placed, waiting for price to reach 2350
```

### Example 3: Stop-Loss with Stop-Limit Order

```
Menu: [3] Place Stop-Limit Order

Trading pair: BTCUSDT
Current price: 43000.00
Side: SELL
Quantity: 0.001
Stop price: 42000.00   (trigger)
Limit price: 41900.00  (execution)

Result: If price drops to 42000, sells at 41900 or better
Use case: Automatic stop-loss
```

### Example 4: Take-Profit with Stop-Limit Order

```
Menu: [3] Place Stop-Limit Order

Trading pair: ETHUSDT
Current price: 2300.00
Side: SELL
Quantity: 0.01
Stop price: 2400.00   (trigger)
Limit price: 2395.00  (execution)

Result: If price rises to 2400, sells at 2395 or better
Use case: Automatic take-profit
```

### Example 5: Cancel a Limit Order

```
Menu: [2] Place Limit Order
# Place a limit order first

Menu: [4] View Open Orders
# Note the Order ID

Menu: [5] Cancel Order
Symbol: BTCUSDT
Order ID: 123456789
Confirm: yes

Result: Order cancelled successfully
```

---

## Understanding Order Types

### Market Order
- **Executes**: Immediately
- **Price**: Current market price (may vary slightly)
- **Use when**: You want instant execution
- **Risk**: Price slippage in volatile markets

### Limit Order
- **Executes**: Only at your specified price or better
- **Price**: You set it
- **Use when**: You want a specific entry/exit price
- **Risk**: May not fill if price doesn't reach your limit

### Stop-Limit Order (Advanced)
- **Executes**: Two-step process
  1. Wait for stop price to be hit
  2. Place limit order at limit price
- **Use when**: Automated stop-loss or take-profit
- **Risk**: May not fill if price moves too fast

---

## Log Files

### Where to Find Logs
- **File**: `trading_bot.log`
- **Location**: Same folder as main.py

### What's Logged
- API connections and requests
- Order placements and results
- Account operations
- Errors and warnings
- Detailed API responses

### Reading Logs
```bash
# View entire log
type trading_bot.log  # Windows
cat trading_bot.log   # Mac/Linux

# View last 20 lines
powershell "Get-Content trading_bot.log -Tail 20"  # Windows
tail -20 trading_bot.log  # Mac/Linux

# Search for errors
findstr "ERROR" trading_bot.log  # Windows
grep "ERROR" trading_bot.log  # Mac/Linux
```

---

## Testing Checklist

Before submitting, test these operations:

- [ ] Start bot successfully
- [ ] Check BTC price
- [ ] Check account balance
- [ ] Place market BUY order (0.001 BTC)
- [ ] Place market SELL order (0.001 BTC)
- [ ] Place limit order
- [ ] Place stop-limit order
- [ ] View open orders
- [ ] Cancel an order
- [ ] Check order status
- [ ] View positions
- [ ] All operations logged

---

## Performance Tips

### For Best Results

1. **Start small**: Use 0.001 BTC or 0.01 ETH for testing
2. **Check prices first**: Always use option 9 before trading
3. **Verify balance**: Use option 7 to ensure sufficient funds
4. **Set realistic limits**: Don't set limit prices too far from market
5. **Monitor positions**: Use option 8 to track your trades
6. **Read logs**: Check trading_bot.log for details

---

## Security Reminders

🔒 **Important Security Rules**

1. **NEVER** commit .env to GitHub
2. **ONLY** use testnet credentials
3. **DON'T** share your API keys
4. **ENABLE** IP restrictions (optional but recommended)
5. **USE** API keys with minimal permissions

---

## Getting Help

### 1. Check Documentation
- README.md - Comprehensive guide
- QUICK_START.md - Fast setup
- PROJECT_SUMMARY.md - Overview

### 2. Review Logs
```bash
type trading_bot.log
```

### 3. Common Commands
```bash
# Verify Python
python --version

# Check dependencies
pip list

# Test setup
python setup_test.py

# Run bot
python main.py
```

---

## Quick Reference Card

```
┌─────────────────────────────────────────────────────────┐
│ QUICK REFERENCE                                         │
├─────────────────────────────────────────────────────────┤
│ Start Bot:       python main.py                         │
│ Test Setup:      python setup_test.py                   │
│ Install:         pip install -r requirements.txt        │
│ View Logs:       type trading_bot.log                   │
│                                                          │
│ Testnet URL:     https://testnet.binancefuture.com      │
│ Config File:     .env                                    │
│ Log File:        trading_bot.log                        │
│                                                          │
│ Test Symbols:    BTCUSDT, ETHUSDT, BNBUSDT             │
│ Test Quantity:   0.001 (BTC), 0.01 (ETH)               │
│                                                          │
│ Exit Bot:        Option [0] or Ctrl+C                   │
└─────────────────────────────────────────────────────────┘
```

---

**You're all set! Start with `python main.py` and begin trading! 🚀**
