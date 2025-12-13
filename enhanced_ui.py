"""
Enhanced Dynamic UI for Trading Bot
Modern, interactive interface with rich formatting
"""
import sys
import time
import os
from datetime import datetime
from trading_bot import BasicBot
from config import Config
from logger_config import logger
from colorama import init, Fore, Back, Style

# Initialize colorama
init(autoreset=True)

class EnhancedUI:
    """Enhanced dynamic user interface with modern design"""
    
    def __init__(self):
        """Initialize the UI"""
        self.bot = None
        self.running = False
        self.width = 80
        
    def clear_screen(self):
        """Clear the terminal screen"""
        os.system('cls' if os.name == 'nt' else 'clear')
    
    def print_box(self, text, color=Fore.CYAN, style=Style.BRIGHT):
        """Print text in a box"""
        print(color + style + "╔" + "═" * (self.width - 2) + "╗")
        print(color + style + "║" + text.center(self.width - 2) + "║")
        print(color + style + "╚" + "═" * (self.width - 2) + "╝")
    
    def print_section_header(self, text):
        """Print a section header"""
        print(Fore.YELLOW + Style.BRIGHT + "\n┌" + "─" * (self.width - 2) + "┐")
        print(Fore.YELLOW + Style.BRIGHT + "│" + text.center(self.width - 2) + "│")
        print(Fore.YELLOW + Style.BRIGHT + "└" + "─" * (self.width - 2) + "┘")
    
    def loading_animation(self, text="Loading", duration=1):
        """Show loading animation"""
        frames = ["⠋", "⠙", "⠹", "⠸", "⠼", "⠴", "⠦", "⠧", "⠇", "⠏"]
        end_time = time.time() + duration
        i = 0
        while time.time() < end_time:
            sys.stdout.write(f"\r{Fore.CYAN}{frames[i % len(frames)]} {text}...")
            sys.stdout.flush()
            time.sleep(0.1)
            i += 1
        sys.stdout.write("\r" + " " * 50 + "\r")
        sys.stdout.flush()
    
    def print_header(self):
        """Print animated application header"""
        self.clear_screen()
        print(Fore.CYAN + Style.BRIGHT)
        print("""
╔══════════════════════════════════════════════════════════════════════════════╗
║                                                                              ║
║     ██████╗ ██╗███╗   ██╗ █████╗ ███╗   ██╗ ██████╗███████╗                ║
║     ██╔══██╗██║████╗  ██║██╔══██╗████╗  ██║██╔════╝██╔════╝                ║
║     ██████╔╝██║██╔██╗ ██║███████║██╔██╗ ██║██║     █████╗                  ║
║     ██╔══██╗██║██║╚██╗██║██╔══██║██║╚██╗██║██║     ██╔══╝                  ║
║     ██████╔╝██║██║ ╚████║██║  ██║██║ ╚████║╚██████╗███████╗                ║
║     ╚═════╝ ╚═╝╚═╝  ╚═══╝╚═╝  ╚═╝╚═╝  ╚═══╝ ╚═════╝╚══════╝                ║
║                                                                              ║
║              ████████╗██████╗  █████╗ ██████╗ ██╗███╗   ██╗ ██████╗        ║
║              ╚══██╔══╝██╔══██╗██╔══██╗██╔══██╗██║████╗  ██║██╔════╝        ║
║                 ██║   ██████╔╝███████║██║  ██║██║██╔██╗ ██║██║  ███╗       ║
║                 ██║   ██╔══██╗██╔══██║██║  ██║██║██║╚██╗██║██║   ██║       ║
║                 ██║   ██║  ██║██║  ██║██████╔╝██║██║ ╚████║╚██████╔╝       ║
║                 ╚═╝   ╚═╝  ╚═╝╚═╝  ╚═╝╚═════╝ ╚═╝╚═╝  ╚═══╝ ╚═════╝        ║
║                                                                              ║
║                        """ + Fore.GREEN + """🤖 FUTURES BOT - TESTNET 🚀""" + Fore.CYAN + """                       ║
║                                                                              ║
╚══════════════════════════════════════════════════════════════════════════════╝
        """)
        print(Fore.YELLOW + Style.BRIGHT + "                        Professional Trading Interface v2.0")
        print(Fore.WHITE + Style.DIM + f"                            {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
    
    def print_menu(self):
        """Print dynamic menu with icons"""
        print(Fore.CYAN + Style.BRIGHT + "\n╔═══════════════════════════════ MAIN MENU ══════════════════════════════════╗")
        
        menu_items = [
            ("1", "📊 Place Market Order", "Execute instant buy/sell at current price"),
            ("2", "💰 Place Limit Order", "Set your desired price for execution"),
            ("3", "🎯 Place Stop-Limit Order", "Advanced conditional orders"),
            ("4", "📋 View Open Orders", "See all pending orders"),
            ("5", "❌ Cancel Order", "Cancel a specific order"),
            ("6", "🔍 Check Order Status", "Get detailed order information"),
            ("7", "💵 View Account Balance", "Check your USDT balance"),
            ("8", "📈 View Positions", "See your open positions & PnL"),
            ("9", "💹 Get Current Price", "Real-time market price lookup"),
            ("10", "📊 Market Dashboard", "Live market overview"),
        ]
        
        for num, icon_title, desc in menu_items:
            print(Fore.WHITE + "║ " + Fore.GREEN + f"[{num.rjust(2)}]" + 
                  Fore.CYAN + Style.BRIGHT + f"  {icon_title.ljust(30)}" + 
                  Fore.WHITE + Style.DIM + f"│ {desc.ljust(35)}" + Fore.WHITE + "║")
        
        print(Fore.WHITE + "║" + " " * 78 + "║")
        print(Fore.WHITE + "║ " + Fore.RED + Style.BRIGHT + "[0] " + 
              Fore.RED + "🚪 Exit" + " " * 66 + Fore.WHITE + "║")
        print(Fore.CYAN + Style.BRIGHT + "╚════════════════════════════════════════════════════════════════════════════╝")
    
    def print_status_bar(self):
        """Print status bar with account info"""
        if self.bot:
            try:
                account = self.bot.client.futures_account()
                balance = float(account.get('totalWalletBalance', 0))
                pnl = float(account.get('totalUnrealizedProfit', 0))
                
                status = f"💰 Balance: ${balance:,.2f} USDT"
                if pnl >= 0:
                    status += f" │ 📈 PnL: {Fore.GREEN}+${pnl:,.2f}{Fore.YELLOW}"
                else:
                    status += f" │ 📉 PnL: {Fore.RED}${pnl:,.2f}{Fore.YELLOW}"
                
                print(Fore.YELLOW + Style.BRIGHT + "╭" + "─" * (self.width - 2) + "╮")
                print(Fore.YELLOW + Style.BRIGHT + "│ " + status + " " * (self.width - len(status) - 20) + "│")
                print(Fore.YELLOW + Style.BRIGHT + "╰" + "─" * (self.width - 2) + "╯")
            except:
                pass
    
    def get_input(self, prompt, input_type=str, required=True, validator=None):
        """Enhanced input with styling"""
        while True:
            try:
                user_input = input(Fore.CYAN + "➤ " + Fore.WHITE + prompt + Fore.GREEN + " ").strip()
                
                if not user_input and not required:
                    return None
                
                if not user_input and required:
                    print(Fore.RED + "✗ This field is required. Please try again.")
                    continue
                
                if input_type == float:
                    value = float(user_input)
                elif input_type == int:
                    value = int(user_input)
                else:
                    value = user_input
                
                if validator and not validator(value):
                    print(Fore.RED + "✗ Invalid input. Please try again.")
                    continue
                
                return value
                
            except ValueError:
                print(Fore.RED + f"✗ Invalid input type. Expected {input_type.__name__}.")
            except KeyboardInterrupt:
                print("\n" + Fore.YELLOW + "⚠ Operation cancelled.")
                return None
    
    def validate_side(self, side):
        """Validate order side"""
        return side.upper() in ['BUY', 'SELL']
    
    def validate_positive(self, value):
        """Validate positive number"""
        return value > 0
    
    def print_table(self, headers, rows, title=None):
        """Print data in a formatted table"""
        if title:
            print(Fore.CYAN + Style.BRIGHT + f"\n┌─ {title} " + "─" * (self.width - len(title) - 5) + "┐")
        
        col_widths = [max(len(str(row[i])) for row in [headers] + rows) + 2 for i in range(len(headers))]
        
        # Headers
        header_line = "│ "
        for i, header in enumerate(headers):
            header_line += Fore.YELLOW + Style.BRIGHT + str(header).ljust(col_widths[i]) + Fore.WHITE + "│ "
        print(header_line[:-2] + "│")
        
        print("├" + "┼".join(["─" * (w + 1) for w in col_widths]) + "┤")
        
        # Rows
        for row in rows:
            row_line = "│ "
            for i, cell in enumerate(row):
                row_line += Fore.WHITE + str(cell).ljust(col_widths[i]) + "│ "
            print(row_line[:-2] + "│")
        
        print(Fore.CYAN + "└" + "─" * (self.width - 2) + "┘")
    
    def market_order_menu(self):
        """Enhanced market order interface"""
        self.print_section_header("📊 MARKET ORDER")
        
        symbol = self.get_input("Trading pair (e.g., BTCUSDT): ", str).upper()
        
        self.loading_animation("Fetching current price", 0.5)
        current_price = self.bot.get_current_price(symbol)
        
        if current_price:
            print(Fore.GREEN + Style.BRIGHT + f"✓ Current {symbol} price: " + 
                  Fore.YELLOW + f"${current_price:,.2f}")
        
        side = self.get_input("Side (BUY/SELL): ", str, validator=self.validate_side).upper()
        quantity = self.get_input("Quantity: ", float, validator=self.validate_positive)
        
        if not quantity:
            return
        
        # Calculate estimated cost
        if current_price:
            estimated = current_price * quantity
            print(Fore.YELLOW + f"\n💰 Estimated cost: ${estimated:,.2f} USDT")
        
        # Confirmation box
        print(Fore.YELLOW + Style.BRIGHT + "\n╔════════════════════ ORDER CONFIRMATION ═══════════════════╗")
        print(Fore.WHITE + f"║  Type:     {Fore.CYAN}MARKET {side}" + " " * 37 + Fore.WHITE + "║")
        print(Fore.WHITE + f"║  Symbol:   {Fore.CYAN}{symbol}" + " " * (49 - len(symbol)) + Fore.WHITE + "║")
        print(Fore.WHITE + f"║  Quantity: {Fore.CYAN}{quantity}" + " " * (49 - len(str(quantity))) + Fore.WHITE + "║")
        print(Fore.YELLOW + Style.BRIGHT + "╚═══════════════════════════════════════════════════════════╝")
        
        confirm = self.get_input("Type 'yes' to confirm: ", str)
        
        if confirm.lower() != 'yes':
            print(Fore.RED + "✗ Order cancelled.")
            return
        
        self.loading_animation("Placing order", 1)
        result = self.bot.place_market_order(symbol, side, quantity)
        
        if result:
            print(Fore.GREEN + Style.BRIGHT + "\n✓ ORDER EXECUTED SUCCESSFULLY!")
            self.display_order_result(result)
        else:
            print(Fore.RED + "\n✗ Order failed. Check logs for details.")
    
    def limit_order_menu(self):
        """Enhanced limit order interface"""
        self.print_section_header("💰 LIMIT ORDER")
        
        symbol = self.get_input("Trading pair (e.g., BTCUSDT): ", str).upper()
        
        self.loading_animation("Fetching current price", 0.5)
        current_price = self.bot.get_current_price(symbol)
        
        if current_price:
            print(Fore.GREEN + Style.BRIGHT + f"✓ Current {symbol} price: " + 
                  Fore.YELLOW + f"${current_price:,.2f}")
        
        side = self.get_input("Side (BUY/SELL): ", str, validator=self.validate_side).upper()
        quantity = self.get_input("Quantity: ", float, validator=self.validate_positive)
        price = self.get_input("Limit price: ", float, validator=self.validate_positive)
        
        if not quantity or not price:
            return
        
        # Price comparison
        if current_price:
            diff_pct = ((price - current_price) / current_price) * 100
            if side == "BUY" and diff_pct > 0:
                print(Fore.YELLOW + f"⚠ Warning: Buying {diff_pct:+.2f}% above market price")
            elif side == "SELL" and diff_pct < 0:
                print(Fore.YELLOW + f"⚠ Warning: Selling {diff_pct:.2f}% below market price")
        
        # Confirmation
        print(Fore.YELLOW + Style.BRIGHT + "\n╔════════════════════ ORDER CONFIRMATION ═══════════════════╗")
        print(Fore.WHITE + f"║  Type:     {Fore.CYAN}LIMIT {side}" + " " * 38 + Fore.WHITE + "║")
        print(Fore.WHITE + f"║  Symbol:   {Fore.CYAN}{symbol}" + " " * (49 - len(symbol)) + Fore.WHITE + "║")
        print(Fore.WHITE + f"║  Quantity: {Fore.CYAN}{quantity}" + " " * (49 - len(str(quantity))) + Fore.WHITE + "║")
        print(Fore.WHITE + f"║  Price:    {Fore.CYAN}${price:,.2f}" + " " * (46 - len(f"${price:,.2f}")) + Fore.WHITE + "║")
        print(Fore.YELLOW + Style.BRIGHT + "╚═══════════════════════════════════════════════════════════╝")
        
        confirm = self.get_input("Type 'yes' to confirm: ", str)
        
        if confirm.lower() != 'yes':
            print(Fore.RED + "✗ Order cancelled.")
            return
        
        self.loading_animation("Placing order", 1)
        result = self.bot.place_limit_order(symbol, side, quantity, price)
        
        if result:
            print(Fore.GREEN + Style.BRIGHT + "\n✓ ORDER PLACED SUCCESSFULLY!")
            self.display_order_result(result)
        else:
            print(Fore.RED + "\n✗ Order failed. Check logs for details.")
    
    def stop_limit_order_menu(self):
        """Enhanced stop-limit order interface"""
        self.print_section_header("🎯 STOP-LIMIT ORDER (ADVANCED)")
        
        symbol = self.get_input("Trading pair (e.g., BTCUSDT): ", str).upper()
        
        self.loading_animation("Fetching current price", 0.5)
        current_price = self.bot.get_current_price(symbol)
        
        if current_price:
            print(Fore.GREEN + Style.BRIGHT + f"✓ Current {symbol} price: " + 
                  Fore.YELLOW + f"${current_price:,.2f}")
        
        side = self.get_input("Side (BUY/SELL): ", str, validator=self.validate_side).upper()
        quantity = self.get_input("Quantity: ", float, validator=self.validate_positive)
        stop_price = self.get_input("Stop price (trigger): ", float, validator=self.validate_positive)
        limit_price = self.get_input("Limit price (execution): ", float, validator=self.validate_positive)
        
        if not quantity or not stop_price or not limit_price:
            return
        
        # Confirmation
        print(Fore.YELLOW + Style.BRIGHT + "\n╔════════════════════ ORDER CONFIRMATION ═══════════════════╗")
        print(Fore.WHITE + f"║  Type:        {Fore.CYAN}STOP-LIMIT {side}" + " " * 31 + Fore.WHITE + "║")
        print(Fore.WHITE + f"║  Symbol:      {Fore.CYAN}{symbol}" + " " * (46 - len(symbol)) + Fore.WHITE + "║")
        print(Fore.WHITE + f"║  Quantity:    {Fore.CYAN}{quantity}" + " " * (46 - len(str(quantity))) + Fore.WHITE + "║")
        print(Fore.WHITE + f"║  Stop Price:  {Fore.CYAN}${stop_price:,.2f}" + " " * (43 - len(f"${stop_price:,.2f}")) + Fore.WHITE + "║")
        print(Fore.WHITE + f"║  Limit Price: {Fore.CYAN}${limit_price:,.2f}" + " " * (43 - len(f"${limit_price:,.2f}")) + Fore.WHITE + "║")
        print(Fore.YELLOW + Style.BRIGHT + "╚═══════════════════════════════════════════════════════════╝")
        
        confirm = self.get_input("Type 'yes' to confirm: ", str)
        
        if confirm.lower() != 'yes':
            print(Fore.RED + "✗ Order cancelled.")
            return
        
        self.loading_animation("Placing order", 1)
        result = self.bot.place_stop_limit_order(symbol, side, quantity, stop_price, limit_price)
        
        if result:
            print(Fore.GREEN + Style.BRIGHT + "\n✓ STOP-LIMIT ORDER PLACED!")
            self.display_order_result(result)
        else:
            print(Fore.RED + "\n✗ Order failed. Check logs for details.")
    
    def view_open_orders_menu(self):
        """Enhanced open orders view"""
        self.print_section_header("📋 OPEN ORDERS")
        
        symbol = self.get_input("Symbol (or press Enter for all): ", str, required=False)
        
        self.loading_animation("Fetching orders", 0.5)
        
        if symbol:
            orders = self.bot.get_open_orders(symbol.upper())
        else:
            orders = self.bot.get_open_orders()
        
        if orders and len(orders) > 0:
            print(Fore.GREEN + f"\n✓ Found {len(orders)} open order(s)\n")
            
            for order in orders:
                print(Fore.CYAN + "┌" + "─" * 78 + "┐")
                print(Fore.WHITE + f"│ Order ID: {Fore.YELLOW}{order.get('orderId')}" + " " * (68 - len(str(order.get('orderId')))) + "│")
                print(Fore.WHITE + f"│ Symbol:   {Fore.CYAN}{order.get('symbol')}" + " " * (68 - len(order.get('symbol', ''))) + "│")
                print(Fore.WHITE + f"│ Type:     {Fore.MAGENTA}{order.get('type')} {order.get('side')}" + 
                      " " * (67 - len(f"{order.get('type')} {order.get('side')}")) + "│")
                print(Fore.WHITE + f"│ Status:   {Fore.GREEN}{order.get('status')}" + " " * (68 - len(order.get('status', ''))) + "│")
                print(Fore.WHITE + f"│ Quantity: {order.get('origQty')}" + " " * (67 - len(str(order.get('origQty', '')))) + "│")
                if order.get('price'):
                    print(Fore.WHITE + f"│ Price:    ${float(order.get('price')):,.2f}" + 
                          " " * (66 - len(f"${float(order.get('price')):,.2f}")) + "│")
                print(Fore.CYAN + "└" + "─" * 78 + "┘\n")
        else:
            print(Fore.YELLOW + "\n⚠ No open orders found.")
    
    def market_dashboard_menu(self):
        """Display live market dashboard"""
        self.print_section_header("📊 MARKET DASHBOARD")
        
        symbols = ['BTCUSDT', 'ETHUSDT', 'BNBUSDT', 'ADAUSDT', 'SOLUSDT']
        
        self.loading_animation("Fetching market data", 1)
        
        print(Fore.CYAN + Style.BRIGHT + "\n╔═════════════════════════ LIVE PRICES ═════════════════════════╗")
        
        for symbol in symbols:
            try:
                price = self.bot.get_current_price(symbol)
                if price:
                    ticker = self.bot.client.futures_ticker(symbol=symbol)
                    change_pct = float(ticker.get('priceChangePercent', 0))
                    
                    color = Fore.GREEN if change_pct >= 0 else Fore.RED
                    arrow = "▲" if change_pct >= 0 else "▼"
                    
                    print(Fore.WHITE + f"║ {symbol.ljust(12)} │ " + 
                          Fore.YELLOW + f"${price:>12,.2f}" + Fore.WHITE + " │ " +
                          color + f"{arrow} {change_pct:>6.2f}%" + " " * 15 + Fore.WHITE + "║")
            except:
                pass
        
        print(Fore.CYAN + Style.BRIGHT + "╚═══════════════════════════════════════════════════════════════╝")
    
    def display_order_result(self, order):
        """Display order result in a box"""
        print(Fore.GREEN + Style.BRIGHT + "\n╔════════════════════ ORDER DETAILS ════════════════════╗")
        print(Fore.WHITE + f"║  Order ID:  {Fore.YELLOW}{order.get('orderId', 'N/A')}" + 
              " " * (46 - len(str(order.get('orderId', 'N/A')))) + Fore.WHITE + "║")
        print(Fore.WHITE + f"║  Symbol:    {Fore.CYAN}{order.get('symbol', 'N/A')}" + 
              " " * (46 - len(order.get('symbol', 'N/A'))) + Fore.WHITE + "║")
        print(Fore.WHITE + f"║  Side:      {Fore.MAGENTA}{order.get('side', 'N/A')}" + 
              " " * (46 - len(order.get('side', 'N/A'))) + Fore.WHITE + "║")
        print(Fore.WHITE + f"║  Type:      {Fore.CYAN}{order.get('type', 'N/A')}" + 
              " " * (46 - len(order.get('type', 'N/A'))) + Fore.WHITE + "║")
        print(Fore.WHITE + f"║  Status:    {Fore.GREEN}{order.get('status', 'N/A')}" + 
              " " * (46 - len(order.get('status', 'N/A'))) + Fore.WHITE + "║")
        print(Fore.WHITE + f"║  Quantity:  {order.get('origQty', 'N/A')}" + 
              " " * (46 - len(str(order.get('origQty', 'N/A')))) + Fore.WHITE + "║")
        
        if order.get('price'):
            print(Fore.WHITE + f"║  Price:     ${float(order.get('price')):,.2f}" + 
                  " " * (44 - len(f"${float(order.get('price')):,.2f}")) + Fore.WHITE + "║")
        
        if order.get('avgPrice'):
            print(Fore.WHITE + f"║  Avg Price: ${float(order.get('avgPrice')):,.2f}" + 
                  " " * (44 - len(f"${float(order.get('avgPrice')):,.2f}")) + Fore.WHITE + "║")
        
        print(Fore.GREEN + Style.BRIGHT + "╚═══════════════════════════════════════════════════════╝")
    
    def run(self):
        """Main application loop"""
        try:
            Config.validate()
            
            self.print_header()
            self.loading_animation("Initializing trading bot", 1.5)
            
            self.bot = BasicBot()
            
            print(Fore.GREEN + Style.BRIGHT + "✓ Bot initialized successfully!\n")
            time.sleep(0.5)
            
            self.running = True
            
            while self.running:
                try:
                    self.print_status_bar()
                    self.print_menu()
                    
                    choice = self.get_input("Select an option: ", str)
                    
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
                    elif choice == '10':
                        self.market_dashboard_menu()
                    elif choice == '0':
                        print(Fore.YELLOW + "\n👋 Exiting trading bot...")
                        self.loading_animation("Shutting down", 0.5)
                        self.running = False
                    else:
                        print(Fore.RED + "\n✗ Invalid choice. Please try again.")
                    
                    if self.running:
                        input(Fore.CYAN + "\n⏎ Press Enter to continue...")
                        self.clear_screen()
                
                except KeyboardInterrupt:
                    print("\n" + Fore.YELLOW + "⚠ Interrupted by user.")
                    self.running = False
                except Exception as e:
                    logger.error(f"Error in menu loop: {str(e)}")
                    print(Fore.RED + f"✗ An error occurred: {str(e)}")
                    input(Fore.YELLOW + "\n⏎ Press Enter to continue...")
            
            print(Fore.GREEN + Style.BRIGHT + "\n✨ Thank you for using the trading bot!")
            print(Fore.CYAN + "📄 Check trading_bot.log for detailed execution logs.\n")
            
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
    
    def cancel_order_menu(self):
        """Cancel order menu"""
        self.print_section_header("❌ CANCEL ORDER")
        
        symbol = self.get_input("Trading pair: ", str).upper()
        order_id = self.get_input("Order ID: ", int)
        
        if not order_id:
            return
        
        confirm = self.get_input(f"Confirm cancel order {order_id} for {symbol}? (yes/no): ", str)
        
        if confirm.lower() != 'yes':
            print(Fore.RED + "✗ Cancellation aborted.")
            return
        
        self.loading_animation("Cancelling order", 0.5)
        result = self.bot.cancel_order(symbol, order_id)
        
        if result:
            print(Fore.GREEN + Style.BRIGHT + f"\n✓ Order {order_id} cancelled successfully!")
        else:
            print(Fore.RED + "\n✗ Cancellation failed.")
    
    def check_order_status_menu(self):
        """Check order status"""
        self.print_section_header("🔍 CHECK ORDER STATUS")
        
        symbol = self.get_input("Trading pair: ", str).upper()
        order_id = self.get_input("Order ID: ", int)
        
        if not order_id:
            return
        
        self.loading_animation("Fetching order status", 0.5)
        order = self.bot.get_order_status(symbol, order_id)
        
        if order:
            self.display_order_result(order)
        else:
            print(Fore.RED + "\n✗ Failed to retrieve order status.")
    
    def view_balance_menu(self):
        """View account balance"""
        self.print_section_header("💵 ACCOUNT BALANCE")
        
        self.loading_animation("Fetching balance", 0.5)
        account = self.bot.get_account_balance()
        
        if account:
            balance = float(account.get('totalWalletBalance', 0))
            available = float(account.get('availableBalance', 0))
            pnl = float(account.get('totalUnrealizedProfit', 0))
            
            print(Fore.GREEN + Style.BRIGHT + "\n╔═══════════════════ ACCOUNT SUMMARY ═══════════════════╗")
            print(Fore.WHITE + f"║  Total Balance:      {Fore.YELLOW}${balance:>12,.2f} USDT" + " " * 16 + Fore.WHITE + "║")
            print(Fore.WHITE + f"║  Available Balance:  {Fore.GREEN}${available:>12,.2f} USDT" + " " * 16 + Fore.WHITE + "║")
            
            pnl_color = Fore.GREEN if pnl >= 0 else Fore.RED
            print(Fore.WHITE + f"║  Unrealized PnL:     {pnl_color}${pnl:>12,.2f} USDT" + " " * 16 + Fore.WHITE + "║")
            print(Fore.GREEN + Style.BRIGHT + "╚═══════════════════════════════════════════════════════╝")
    
    def view_positions_menu(self):
        """View positions"""
        self.print_section_header("📈 POSITIONS")
        
        symbol = self.get_input("Symbol (or press Enter for all): ", str, required=False)
        
        self.loading_animation("Fetching positions", 0.5)
        
        if symbol:
            positions = self.bot.get_position_info(symbol.upper())
        else:
            positions = self.bot.get_position_info()
        
        if positions:
            active = [p for p in positions if float(p.get('positionAmt', 0)) != 0]
            
            if active:
                print(Fore.GREEN + f"\n✓ Found {len(active)} active position(s)\n")
                
                for pos in active:
                    pnl = float(pos.get('unRealizedProfit', 0))
                    pnl_color = Fore.GREEN if pnl >= 0 else Fore.RED
                    
                    print(Fore.CYAN + "┌" + "─" * 78 + "┐")
                    print(Fore.WHITE + f"│ Symbol:       {Fore.CYAN}{pos['symbol']}" + " " * (63 - len(pos['symbol'])) + "│")
                    print(Fore.WHITE + f"│ Amount:       {pos['positionAmt']}" + " " * (63 - len(pos['positionAmt'])) + "│")
                    print(Fore.WHITE + f"│ Entry Price:  ${float(pos['entryPrice']):,.2f}" + 
                          " " * (61 - len(f"${float(pos['entryPrice']):,.2f}")) + "│")
                    print(Fore.WHITE + f"│ Mark Price:   ${float(pos['markPrice']):,.2f}" + 
                          " " * (61 - len(f"${float(pos['markPrice']):,.2f}")) + "│")
                    print(Fore.WHITE + f"│ Unreal. PnL:  {pnl_color}${pnl:,.2f}" + 
                          " " * (61 - len(f"${pnl:,.2f}")) + Fore.WHITE + "│")
                    print(Fore.CYAN + "└" + "─" * 78 + "┘\n")
            else:
                print(Fore.YELLOW + "\n⚠ No active positions.")
        else:
            print(Fore.RED + "\n✗ Failed to retrieve positions.")
    
    def get_price_menu(self):
        """Get current price"""
        self.print_section_header("💹 CURRENT PRICE")
        
        symbol = self.get_input("Trading pair (e.g., BTCUSDT): ", str).upper()
        
        self.loading_animation("Fetching price", 0.5)
        price = self.bot.get_current_price(symbol)
        
        if price:
            try:
                ticker = self.bot.client.futures_ticker(symbol=symbol)
                change_pct = float(ticker.get('priceChangePercent', 0))
                volume = float(ticker.get('volume', 0))
                
                color = Fore.GREEN if change_pct >= 0 else Fore.RED
                arrow = "▲" if change_pct >= 0 else "▼"
                
                print(Fore.CYAN + Style.BRIGHT + "\n╔════════════════════ PRICE INFO ═══════════════════╗")
                print(Fore.WHITE + f"║  Symbol:      {Fore.CYAN}{symbol}" + " " * (39 - len(symbol)) + Fore.WHITE + "║")
                print(Fore.WHITE + f"║  Price:       {Fore.YELLOW}${price:,.2f}" + 
                      " " * (37 - len(f"${price:,.2f}")) + Fore.WHITE + "║")
                print(Fore.WHITE + f"║  24h Change:  {color}{arrow} {change_pct:+.2f}%" + 
                      " " * (34 - len(f"{arrow} {change_pct:+.2f}%")) + Fore.WHITE + "║")
                print(Fore.WHITE + f"║  24h Volume:  {volume:,.0f}" + 
                      " " * (37 - len(f"{volume:,.0f}")) + Fore.WHITE + "║")
                print(Fore.CYAN + Style.BRIGHT + "╚═══════════════════════════════════════════════════╝")
            except:
                print(Fore.GREEN + Style.BRIGHT + f"\n✓ Current {symbol} price: {Fore.YELLOW}${price:,.2f}")
        else:
            print(Fore.RED + "\n✗ Failed to retrieve price.")

def main():
    """Entry point"""
    ui = EnhancedUI()
    sys.exit(ui.run())

if __name__ == "__main__":
    main()
