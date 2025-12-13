# Quick Start Guide

## Step-by-Step Setup (5 minutes)

### Step 1: Get Testnet Credentials
1. Go to https://testnet.binancefuture.com
2. Click "Login" and use GitHub or Google
3. Once logged in, click on your profile → API Key
4. Click "Generate API Key"
5. Save both the API Key and Secret Key (you won't see the secret again!)

### Step 2: Setup the Bot
1. Open the "trading bot" folder in your terminal
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

3. Create your .env file:
   ```bash
   copy .env.example .env
   ```

4. Open .env in a text editor and paste your credentials:
   ```
   BINANCE_API_KEY=paste_your_key_here
   BINANCE_API_SECRET=paste_your_secret_here
   ```

### Step 3: Verify Setup
Run the test script:
```bash
python setup_test.py
```

If all checks pass, you're ready!

### Step 4: Run the Bot
```bash
python main.py
```

## First Trade Example

1. Start the bot: `python main.py`
2. Press `9` to check current BTC price
3. Press `1` to place a market order
4. Enter `BTCUSDT`
5. Enter `BUY`
6. Enter `0.001` (small amount for testing)
7. Type `yes` to confirm
8. Your order executes instantly!
9. Check `trading_bot.log` for detailed logs

## Getting Testnet Funds

On the Binance Futures Testnet:
1. Login to https://testnet.binancefuture.com
2. You should automatically receive test USDT
3. If not, there's usually a "Get Test Funds" button

## Troubleshooting

**"API credentials not found"**
- Make sure .env file exists in the same folder as main.py
- Check that credentials are not still "your_api_key_here"

**"Connection failed"**
- Verify you're using Testnet credentials (not production)
- Check your internet connection
- Make sure API key has Futures permissions enabled

**"Invalid symbol"**
- Use uppercase: BTCUSDT not btcusdt
- Check the symbol exists on Binance Futures

## Tips for Testing

1. **Start small**: Use tiny quantities like 0.001 BTC
2. **Check prices first**: Use option 9 to see current price
3. **View balance**: Use option 7 to check your funds
4. **Check logs**: Look at trading_bot.log for details
5. **Open orders**: Use option 4 to see pending orders

## Common Test Scenarios

### Test Market Order
```
Symbol: BTCUSDT
Side: BUY
Quantity: 0.001
Result: Instant execution
```

### Test Limit Order
```
Symbol: ETHUSDT
Side: BUY
Quantity: 0.01
Price: 10% below current (won't fill immediately)
Result: Order placed, waiting
```

### Test Stop-Limit
```
Symbol: BTCUSDT
Side: SELL
Quantity: 0.001
Stop: Current price + 5%
Limit: Current price + 4%
Result: Order placed, activates if price rises
```

## Ready for Submission?

✅ Code working and tested
✅ Multiple successful orders
✅ Log file showing executions
✅ README explaining features
✅ Clean code structure

Send to:
- saami@bajarangs.com
- nagasai@bajarangs.com
- chetan@bajarangs.com
- CC: sonika@primetrade.ai

Subject: "Junior Python Developer – Crypto Trading Bot"

Good luck! 🚀
