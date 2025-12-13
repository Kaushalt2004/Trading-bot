"""
Example usage script demonstrating the trading bot capabilities
This is for reference only - the actual trading is done through main.py CLI
"""

from trading_bot import BasicBot
from config import Config

def example_usage():
    """
    Example code showing how to use the bot programmatically
    For actual trading, use the CLI (python main.py)
    """
    
    # Initialize the bot
    # It will automatically use credentials from .env file
    bot = BasicBot()
    
    # Example 1: Get current price
    print("\n=== Example 1: Get Current Price ===")
    price = bot.get_current_price('BTCUSDT')
    print(f"Current BTC price: ${price}")
    
    # Example 2: Get account balance
    print("\n=== Example 2: Check Account Balance ===")
    bot.get_account_balance()
    
    # Example 3: Place a market order (COMMENTED OUT FOR SAFETY)
    # UNCOMMENT TO ACTUALLY PLACE ORDERS
    """
    print("\n=== Example 3: Place Market Order ===")
    order = bot.place_market_order(
        symbol='BTCUSDT',
        side='BUY',
        quantity=0.001
    )
    if order:
        print(f"Order ID: {order['orderId']}")
    """
    
    # Example 4: Place a limit order (COMMENTED OUT FOR SAFETY)
    """
    print("\n=== Example 4: Place Limit Order ===")
    current_price = bot.get_current_price('ETHUSDT')
    limit_price = current_price * 0.95  # 5% below current price
    
    order = bot.place_limit_order(
        symbol='ETHUSDT',
        side='BUY',
        quantity=0.01,
        price=limit_price
    )
    if order:
        print(f"Limit order placed at ${limit_price}")
    """
    
    # Example 5: View open orders
    print("\n=== Example 5: View Open Orders ===")
    orders = bot.get_open_orders()
    print(f"You have {len(orders) if orders else 0} open orders")
    
    # Example 6: Place a stop-limit order (COMMENTED OUT FOR SAFETY)
    """
    print("\n=== Example 6: Place Stop-Limit Order (Advanced) ===")
    current_price = bot.get_current_price('BTCUSDT')
    stop_price = current_price * 1.05  # Trigger at 5% higher
    limit_price = current_price * 1.04  # Execute at 4% higher
    
    order = bot.place_stop_limit_order(
        symbol='BTCUSDT',
        side='SELL',
        quantity=0.001,
        stop_price=stop_price,
        limit_price=limit_price
    )
    """
    
    # Example 7: Get positions
    print("\n=== Example 7: View Positions ===")
    bot.get_position_info()
    
    print("\n" + "="*60)
    print("For interactive trading, run: python main.py")
    print("="*60)

if __name__ == "__main__":
    try:
        # Validate configuration
        Config.validate()
        
        # Run examples
        example_usage()
        
    except ValueError as e:
        print(f"Configuration Error: {e}")
        print("\nPlease create a .env file with your Binance Testnet credentials")
        print("See .env.example for template")
    except Exception as e:
        print(f"Error: {e}")
        print("\nCheck that:")
        print("1. You've installed requirements: pip install -r requirements.txt")
        print("2. Your .env file is configured correctly")
        print("3. Your Binance Testnet credentials are valid")
