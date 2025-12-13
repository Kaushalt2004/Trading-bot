"""
Command-line interface for the trading bot
Provides interactive menu and input validation
"""
import sys
from trading_bot import BasicBot
from config import Config
from logger_config import logger
from colorama import init, Fore, Style

# Initialize colorama for colored terminal output
init(autoreset=True)

class TradingBotCLI:
    """Interactive command-line interface for the trading bot"""
    
    def __init__(self):
        """Initialize the CLI"""
        self.bot = None
        self.running = False
    
    def print_header(self):
        """Print application header"""
        print("\n" + "="*60)
        print(Fore.CYAN + Style.BRIGHT + "    BINANCE FUTURES TRADING BOT - TESTNET")
        print("="*60 + "\n")
    
    def print_menu(self):
        """Print main menu"""
        print(Fore.YELLOW + "\n" + "─"*60)
        print(Fore.GREEN + Style.BRIGHT + "MAIN MENU")
        print(Fore.YELLOW + "─"*60)
        print(Fore.CYAN + "[1]  Place Market Order")
        print(Fore.CYAN + "[2]  Place Limit Order")
        print(Fore.CYAN + "[3]  Place Stop-Limit Order (Advanced)")
        print(Fore.CYAN + "[4]  View Open Orders")
        print(Fore.CYAN + "[5]  Cancel Order")
        print(Fore.CYAN + "[6]  Check Order Status")
        print(Fore.CYAN + "[7]  View Account Balance")
        print(Fore.CYAN + "[8]  View Positions")
        print(Fore.CYAN + "[9]  Get Current Price")
        print(Fore.RED + "[0]  Exit")
        print(Fore.YELLOW + "─"*60)
    
    def get_input(self, prompt, input_type=str, required=True, validator=None):
        """
        Get and validate user input
        
        Args:
            prompt: Input prompt message
            input_type: Expected input type (str, int, float)
            required: Whether input is required
            validator: Optional validation function
            
        Returns:
            Validated input value
        """
        while True:
            try:
                user_input = input(Fore.WHITE + prompt).strip()
                
                if not user_input and not required:
                    return None
                
                if not user_input and required:
                    print(Fore.RED + "This field is required. Please try again.")
                    continue
                
                # Convert to appropriate type
                if input_type == float:
                    value = float(user_input)
                elif input_type == int:
                    value = int(user_input)
                else:
                    value = user_input
                
                # Run custom validator if provided
                if validator and not validator(value):
                    print(Fore.RED + "Invalid input. Please try again.")
                    continue
                
                return value
                
            except ValueError:
                print(Fore.RED + f"Invalid input type. Expected {input_type.__name__}.")
            except KeyboardInterrupt:
                print("\n" + Fore.YELLOW + "Operation cancelled.")
                return None
    
    def validate_side(self, side):
        """Validate order side (BUY/SELL)"""
        return side.upper() in ['BUY', 'SELL']
    
    def validate_positive(self, value):
        """Validate that value is positive"""
        return value > 0
    
    def market_order_menu(self):
        """Handle market order placement"""
        print(Fore.GREEN + Style.BRIGHT + "\n=== PLACE MARKET ORDER ===\n")
        
        symbol = self.get_input("Enter trading pair (e.g., BTCUSDT): ", str).upper()
        
        # Show current price
        current_price = self.bot.get_current_price(symbol)
        if current_price:
            print(Fore.CYAN + f"Current price: {current_price}")
        
        side = self.get_input("Enter side (BUY/SELL): ", str, validator=self.validate_side).upper()
        quantity = self.get_input("Enter quantity: ", float, validator=self.validate_positive)
        
        if not quantity:
            return
        
        # Confirm order
        print(Fore.YELLOW + f"\nConfirm {side} {quantity} {symbol} at MARKET price?")
        confirm = self.get_input("Type 'yes' to confirm: ", str)
        
        if confirm.lower() != 'yes':
            print(Fore.RED + "Order cancelled.")
            return
        
        # Place order
        result = self.bot.place_market_order(symbol, side, quantity)
        
        if result:
            print(Fore.GREEN + Style.BRIGHT + "\n✓ ORDER EXECUTED SUCCESSFULLY")
            self.display_order_result(result)
        else:
            print(Fore.RED + "\n✗ Order failed. Check logs for details.")
    
    def limit_order_menu(self):
        """Handle limit order placement"""
        print(Fore.GREEN + Style.BRIGHT + "\n=== PLACE LIMIT ORDER ===\n")
        
        symbol = self.get_input("Enter trading pair (e.g., BTCUSDT): ", str).upper()
        
        # Show current price
        current_price = self.bot.get_current_price(symbol)
        if current_price:
            print(Fore.CYAN + f"Current price: {current_price}")
        
        side = self.get_input("Enter side (BUY/SELL): ", str, validator=self.validate_side).upper()
        quantity = self.get_input("Enter quantity: ", float, validator=self.validate_positive)
        price = self.get_input("Enter limit price: ", float, validator=self.validate_positive)
        
        if not quantity or not price:
            return
        
        # Confirm order
        print(Fore.YELLOW + f"\nConfirm {side} {quantity} {symbol} at {price}?")
        confirm = self.get_input("Type 'yes' to confirm: ", str)
        
        if confirm.lower() != 'yes':
            print(Fore.RED + "Order cancelled.")
            return
        
        # Place order
        result = self.bot.place_limit_order(symbol, side, quantity, price)
        
        if result:
            print(Fore.GREEN + Style.BRIGHT + "\n✓ ORDER PLACED SUCCESSFULLY")
            self.display_order_result(result)
        else:
            print(Fore.RED + "\n✗ Order failed. Check logs for details.")
    
    def stop_limit_order_menu(self):
        """Handle stop-limit order placement (BONUS FEATURE)"""
        print(Fore.GREEN + Style.BRIGHT + "\n=== PLACE STOP-LIMIT ORDER (ADVANCED) ===\n")
        
        symbol = self.get_input("Enter trading pair (e.g., BTCUSDT): ", str).upper()
        
        # Show current price
        current_price = self.bot.get_current_price(symbol)
        if current_price:
            print(Fore.CYAN + f"Current price: {current_price}")
        
        side = self.get_input("Enter side (BUY/SELL): ", str, validator=self.validate_side).upper()
        quantity = self.get_input("Enter quantity: ", float, validator=self.validate_positive)
        stop_price = self.get_input("Enter stop price (trigger): ", float, validator=self.validate_positive)
        limit_price = self.get_input("Enter limit price (execution): ", float, validator=self.validate_positive)
        
        if not quantity or not stop_price or not limit_price:
            return
        
        # Confirm order
        print(Fore.YELLOW + f"\nConfirm {side} {quantity} {symbol}")
        print(Fore.YELLOW + f"Stop Price: {stop_price}, Limit Price: {limit_price}?")
        confirm = self.get_input("Type 'yes' to confirm: ", str)
        
        if confirm.lower() != 'yes':
            print(Fore.RED + "Order cancelled.")
            return
        
        # Place order
        result = self.bot.place_stop_limit_order(symbol, side, quantity, stop_price, limit_price)
        
        if result:
            print(Fore.GREEN + Style.BRIGHT + "\n✓ STOP-LIMIT ORDER PLACED SUCCESSFULLY")
            self.display_order_result(result)
        else:
            print(Fore.RED + "\n✗ Order failed. Check logs for details.")
    
    def view_open_orders_menu(self):
        """View all open orders"""
        print(Fore.GREEN + Style.BRIGHT + "\n=== OPEN ORDERS ===\n")
        
        symbol = self.get_input("Enter symbol (or press Enter for all): ", str, required=False)
        
        if symbol:
            orders = self.bot.get_open_orders(symbol.upper())
        else:
            orders = self.bot.get_open_orders()
        
        if orders:
            if len(orders) == 0:
                print(Fore.YELLOW + "No open orders found.")
            else:
                print(Fore.CYAN + f"\nFound {len(orders)} open order(s):\n")
                for order in orders:
                    self.display_order_result(order)
                    print(Fore.YELLOW + "-" * 50)
        else:
            print(Fore.RED + "Failed to retrieve orders.")
    
    def cancel_order_menu(self):
        """Cancel an order"""
        print(Fore.GREEN + Style.BRIGHT + "\n=== CANCEL ORDER ===\n")
        
        symbol = self.get_input("Enter trading pair: ", str).upper()
        order_id = self.get_input("Enter order ID: ", int)
        
        if not order_id:
            return
        
        # Confirm cancellation
        print(Fore.YELLOW + f"\nConfirm cancel order {order_id} for {symbol}?")
        confirm = self.get_input("Type 'yes' to confirm: ", str)
        
        if confirm.lower() != 'yes':
            print(Fore.RED + "Cancellation aborted.")
            return
        
        result = self.bot.cancel_order(symbol, order_id)
        
        if result:
            print(Fore.GREEN + Style.BRIGHT + f"\n✓ Order {order_id} cancelled successfully")
        else:
            print(Fore.RED + "\n✗ Cancellation failed. Check logs for details.")
    
    def check_order_status_menu(self):
        """Check status of an order"""
        print(Fore.GREEN + Style.BRIGHT + "\n=== CHECK ORDER STATUS ===\n")
        
        symbol = self.get_input("Enter trading pair: ", str).upper()
        order_id = self.get_input("Enter order ID: ", int)
        
        if not order_id:
            return
        
        order = self.bot.get_order_status(symbol, order_id)
        
        if order:
            print(Fore.CYAN + "\nOrder Details:")
            self.display_order_result(order)
        else:
            print(Fore.RED + "\n✗ Failed to retrieve order status.")
    
    def view_balance_menu(self):
        """View account balance"""
        print(Fore.GREEN + Style.BRIGHT + "\n=== ACCOUNT BALANCE ===\n")
        
        account = self.bot.get_account_balance()
        
        if account:
            print(Fore.GREEN + "Balance retrieved successfully. Check logs for details.")
        else:
            print(Fore.RED + "Failed to retrieve balance.")
    
    def view_positions_menu(self):
        """View open positions"""
        print(Fore.GREEN + Style.BRIGHT + "\n=== POSITIONS ===\n")
        
        symbol = self.get_input("Enter symbol (or press Enter for all): ", str, required=False)
        
        if symbol:
            positions = self.bot.get_position_info(symbol.upper())
        else:
            positions = self.bot.get_position_info()
        
        if positions:
            # Filter active positions
            active = [p for p in positions if float(p.get('positionAmt', 0)) != 0]
            
            if active:
                print(Fore.CYAN + f"\nFound {len(active)} active position(s):\n")
                for pos in active:
                    print(Fore.WHITE + f"Symbol: {pos['symbol']}")
                    print(Fore.WHITE + f"Amount: {pos['positionAmt']}")
                    print(Fore.WHITE + f"Entry Price: {pos['entryPrice']}")
                    print(Fore.WHITE + f"Mark Price: {pos['markPrice']}")
                    print(Fore.WHITE + f"Unrealized PnL: {pos['unRealizedProfit']}")
                    print(Fore.YELLOW + "-" * 50)
            else:
                print(Fore.YELLOW + "No active positions.")
        else:
            print(Fore.RED + "Failed to retrieve positions.")
    
    def get_price_menu(self):
        """Get current price for a symbol"""
        print(Fore.GREEN + Style.BRIGHT + "\n=== GET CURRENT PRICE ===\n")
        
        symbol = self.get_input("Enter trading pair (e.g., BTCUSDT): ", str).upper()
        
        price = self.bot.get_current_price(symbol)
        
        if price:
            print(Fore.CYAN + f"\nCurrent {symbol} price: {Fore.GREEN}{price}")
        else:
            print(Fore.RED + "Failed to retrieve price.")
    
    def display_order_result(self, order):
        """Display order details in a formatted way"""
        print(Fore.WHITE + f"Order ID: {order.get('orderId', 'N/A')}")
        print(Fore.WHITE + f"Symbol: {order.get('symbol', 'N/A')}")
        print(Fore.WHITE + f"Side: {order.get('side', 'N/A')}")
        print(Fore.WHITE + f"Type: {order.get('type', 'N/A')}")
        print(Fore.WHITE + f"Status: {order.get('status', 'N/A')}")
        print(Fore.WHITE + f"Quantity: {order.get('origQty', 'N/A')}")
        
        if order.get('price'):
            print(Fore.WHITE + f"Price: {order.get('price')}")
        
        if order.get('stopPrice'):
            print(Fore.WHITE + f"Stop Price: {order.get('stopPrice')}")
        
        if order.get('avgPrice'):
            print(Fore.WHITE + f"Average Price: {order.get('avgPrice')}")
        
        if order.get('executedQty'):
            print(Fore.WHITE + f"Executed Quantity: {order.get('executedQty')}")
        
        if order.get('updateTime'):
            print(Fore.WHITE + f"Time: {order.get('updateTime')}")
    
    def run(self):
        """Main CLI loop"""
        try:
            # Validate configuration
            Config.validate()
            
            # Print header
            self.print_header()
            
            # Initialize bot
            print(Fore.YELLOW + "Initializing trading bot...")
            self.bot = BasicBot()
            print(Fore.GREEN + "✓ Bot initialized successfully!\n")
            
            self.running = True
            
            # Main menu loop
            while self.running:
                try:
                    self.print_menu()
                    
                    choice = self.get_input("\nEnter your choice: ", str)
                    
                    if choice == '1':
                        self.market_order_menu()
                    elif choice == '2':
                        self.limit_order_menu()
                    elif choice == '3':
                        self.stop_limit_order_menu()
                    elif choice == '4':
                        self.view_open_orders_menu()
                    elif choice == '5':
                        self.cancel_order_menu()
                    elif choice == '6':
                        self.check_order_status_menu()
                    elif choice == '7':
                        self.view_balance_menu()
                    elif choice == '8':
                        self.view_positions_menu()
                    elif choice == '9':
                        self.get_price_menu()
                    elif choice == '0':
                        print(Fore.YELLOW + "\nExiting trading bot...")
                        self.running = False
                    else:
                        print(Fore.RED + "\nInvalid choice. Please try again.")
                    
                    if self.running:
                        input(Fore.YELLOW + "\nPress Enter to continue...")
                
                except KeyboardInterrupt:
                    print("\n" + Fore.YELLOW + "Interrupted by user.")
                    self.running = False
                except Exception as e:
                    logger.error(f"Error in menu loop: {str(e)}")
                    print(Fore.RED + f"An error occurred: {str(e)}")
                    input(Fore.YELLOW + "\nPress Enter to continue...")
            
            print(Fore.GREEN + "\nThank you for using the trading bot!")
            print(Fore.CYAN + "Check trading_bot.log for detailed execution logs.\n")
            
        except ValueError as e:
            print(Fore.RED + f"\n✗ Configuration Error: {str(e)}")
            print(Fore.YELLOW + "\nPlease ensure you have:")
            print("1. Created a .env file based on .env.example")
            print("2. Added your Binance Testnet API credentials")
            print("3. Registered at: https://testnet.binancefuture.com\n")
            return 1
        except Exception as e:
            logger.error(f"Fatal error: {str(e)}")
            print(Fore.RED + f"\n✗ Fatal Error: {str(e)}")
            print(Fore.YELLOW + "Check trading_bot.log for details.\n")
            return 1
        
        return 0

def main():
    """Entry point for the CLI application"""
    cli = TradingBotCLI()
    sys.exit(cli.run())

if __name__ == "__main__":
    main()
