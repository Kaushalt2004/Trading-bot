"""
Binance Futures Trading Bot
Supports market orders, limit orders, and advanced order types (Stop-Limit, OCO)
"""
from binance.client import Client
from binance.exceptions import BinanceAPIException, BinanceRequestException
from logger_config import logger
from config import Config
import json
from datetime import datetime

class BasicBot:
    """
    Trading bot for Binance Futures Testnet
    Supports multiple order types and provides detailed logging
    """
    
    def __init__(self, api_key=None, api_secret=None, testnet=True):
        """
        Initialize the trading bot
        
        Args:
            api_key: Binance API key (optional, will use config if not provided)
            api_secret: Binance API secret (optional, will use config if not provided)
            testnet: Whether to use testnet (default: True)
        """
        self.api_key = api_key or Config.API_KEY
        self.api_secret = api_secret or Config.API_SECRET
        self.testnet = testnet
        
        try:
            self.client = Client(self.api_key, self.api_secret, testnet=testnet)
            
            # Set testnet URL for futures
            if testnet:
                self.client.API_URL = Config.TESTNET_URL
            
            logger.info("Trading bot initialized successfully")
            logger.info(f"Using testnet: {testnet}")
            
            # Test connection
            self._test_connection()
            
        except Exception as e:
            logger.error(f"Failed to initialize trading bot: {str(e)}")
            raise
    
    def _test_connection(self):
        """Test API connection and log account information"""
        try:
            # Test connectivity
            status = self.client.futures_ping()
            logger.info("✓ API connection successful")
            
            # Get account info
            account = self.client.futures_account()
            balance = account.get('totalWalletBalance', 'N/A')
            logger.info(f"Account Balance: {balance} USDT")
            
            return True
            
        except BinanceAPIException as e:
            logger.error(f"API Error during connection test: {e}")
            raise
        except Exception as e:
            logger.error(f"Connection test failed: {str(e)}")
            raise
    
    def get_symbol_info(self, symbol):
        """
        Get trading pair information
        
        Args:
            symbol: Trading pair symbol (e.g., 'BTCUSDT')
            
        Returns:
            dict: Symbol information
        """
        try:
            exchange_info = self.client.futures_exchange_info()
            
            for s in exchange_info['symbols']:
                if s['symbol'] == symbol.upper():
                    logger.debug(f"Symbol info for {symbol}: {json.dumps(s, indent=2)}")
                    return s
            
            logger.warning(f"Symbol {symbol} not found")
            return None
            
        except Exception as e:
            logger.error(f"Error getting symbol info: {str(e)}")
            return None
    
    def get_current_price(self, symbol):
        """
        Get current market price for a symbol
        
        Args:
            symbol: Trading pair symbol (e.g., 'BTCUSDT')
            
        Returns:
            float: Current price
        """
        try:
            ticker = self.client.futures_symbol_ticker(symbol=symbol.upper())
            price = float(ticker['price'])
            logger.debug(f"Current price for {symbol}: {price}")
            return price
            
        except Exception as e:
            logger.error(f"Error getting current price: {str(e)}")
            return None
    
    def place_market_order(self, symbol, side, quantity):
        """
        Place a market order
        
        Args:
            symbol: Trading pair symbol (e.g., 'BTCUSDT')
            side: Order side ('BUY' or 'SELL')
            quantity: Order quantity
            
        Returns:
            dict: Order response
        """
        try:
            side = side.upper()
            symbol = symbol.upper()
            
            logger.info(f"Placing MARKET {side} order for {quantity} {symbol}")
            logger.debug(f"Order parameters: symbol={symbol}, side={side}, quantity={quantity}")
            
            order = self.client.futures_create_order(
                symbol=symbol,
                side=side,
                type='MARKET',
                quantity=quantity
            )
            
            logger.info(f"✓ Market order executed successfully")
            logger.info(f"Order ID: {order['orderId']}")
            logger.info(f"Status: {order['status']}")
            logger.info(f"Executed Quantity: {order.get('executedQty', 'N/A')}")
            logger.info(f"Average Price: {order.get('avgPrice', 'N/A')}")
            
            # Log full order details to file
            logger.debug(f"Full order response: {json.dumps(order, indent=2)}")
            
            return order
            
        except BinanceAPIException as e:
            logger.error(f"Binance API Error: {e.status_code} - {e.message}")
            return None
        except BinanceRequestException as e:
            logger.error(f"Binance Request Error: {str(e)}")
            return None
        except Exception as e:
            logger.error(f"Error placing market order: {str(e)}")
            return None
    
    def place_limit_order(self, symbol, side, quantity, price, time_in_force='GTC'):
        """
        Place a limit order
        
        Args:
            symbol: Trading pair symbol (e.g., 'BTCUSDT')
            side: Order side ('BUY' or 'SELL')
            quantity: Order quantity
            price: Limit price
            time_in_force: Time in force (GTC, IOC, FOK) - default GTC
            
        Returns:
            dict: Order response
        """
        try:
            side = side.upper()
            symbol = symbol.upper()
            
            logger.info(f"Placing LIMIT {side} order for {quantity} {symbol} at price {price}")
            logger.debug(f"Order parameters: symbol={symbol}, side={side}, quantity={quantity}, price={price}, timeInForce={time_in_force}")
            
            order = self.client.futures_create_order(
                symbol=symbol,
                side=side,
                type='LIMIT',
                quantity=quantity,
                price=price,
                timeInForce=time_in_force
            )
            
            logger.info(f"✓ Limit order placed successfully")
            logger.info(f"Order ID: {order['orderId']}")
            logger.info(f"Status: {order['status']}")
            logger.info(f"Price: {order.get('price', 'N/A')}")
            logger.info(f"Quantity: {order.get('origQty', 'N/A')}")
            
            # Log full order details to file
            logger.debug(f"Full order response: {json.dumps(order, indent=2)}")
            
            return order
            
        except BinanceAPIException as e:
            logger.error(f"Binance API Error: {e.status_code} - {e.message}")
            return None
        except BinanceRequestException as e:
            logger.error(f"Binance Request Error: {str(e)}")
            return None
        except Exception as e:
            logger.error(f"Error placing limit order: {str(e)}")
            return None
    
    def place_stop_limit_order(self, symbol, side, quantity, stop_price, limit_price, time_in_force='GTC'):
        """
        Place a stop-limit order (BONUS FEATURE)
        
        Args:
            symbol: Trading pair symbol (e.g., 'BTCUSDT')
            side: Order side ('BUY' or 'SELL')
            quantity: Order quantity
            stop_price: Stop price (trigger price)
            limit_price: Limit price (execution price)
            time_in_force: Time in force (GTC, IOC, FOK) - default GTC
            
        Returns:
            dict: Order response
        """
        try:
            side = side.upper()
            symbol = symbol.upper()
            
            logger.info(f"Placing STOP_LIMIT {side} order for {quantity} {symbol}")
            logger.info(f"Stop Price: {stop_price}, Limit Price: {limit_price}")
            logger.debug(f"Order parameters: symbol={symbol}, side={side}, quantity={quantity}, stopPrice={stop_price}, price={limit_price}")
            
            order = self.client.futures_create_order(
                symbol=symbol,
                side=side,
                type='STOP',
                quantity=quantity,
                price=limit_price,
                stopPrice=stop_price,
                timeInForce=time_in_force
            )
            
            logger.info(f"✓ Stop-limit order placed successfully")
            logger.info(f"Order ID: {order['orderId']}")
            logger.info(f"Status: {order['status']}")
            
            # Log full order details to file
            logger.debug(f"Full order response: {json.dumps(order, indent=2)}")
            
            return order
            
        except BinanceAPIException as e:
            logger.error(f"Binance API Error: {e.status_code} - {e.message}")
            return None
        except BinanceRequestException as e:
            logger.error(f"Binance Request Error: {str(e)}")
            return None
        except Exception as e:
            logger.error(f"Error placing stop-limit order: {str(e)}")
            return None
    
    def cancel_order(self, symbol, order_id):
        """
        Cancel an existing order
        
        Args:
            symbol: Trading pair symbol
            order_id: Order ID to cancel
            
        Returns:
            dict: Cancellation response
        """
        try:
            symbol = symbol.upper()
            
            logger.info(f"Canceling order {order_id} for {symbol}")
            
            result = self.client.futures_cancel_order(
                symbol=symbol,
                orderId=order_id
            )
            
            logger.info(f"✓ Order {order_id} canceled successfully")
            logger.debug(f"Cancel response: {json.dumps(result, indent=2)}")
            
            return result
            
        except BinanceAPIException as e:
            logger.error(f"Binance API Error: {e.status_code} - {e.message}")
            return None
        except Exception as e:
            logger.error(f"Error canceling order: {str(e)}")
            return None
    
    def get_open_orders(self, symbol=None):
        """
        Get all open orders
        
        Args:
            symbol: Trading pair symbol (optional, gets all if not specified)
            
        Returns:
            list: List of open orders
        """
        try:
            if symbol:
                symbol = symbol.upper()
                orders = self.client.futures_get_open_orders(symbol=symbol)
                logger.info(f"Found {len(orders)} open orders for {symbol}")
            else:
                orders = self.client.futures_get_open_orders()
                logger.info(f"Found {len(orders)} total open orders")
            
            for order in orders:
                logger.info(f"Order ID: {order['orderId']}, Symbol: {order['symbol']}, "
                          f"Type: {order['type']}, Side: {order['side']}, "
                          f"Status: {order['status']}")
            
            return orders
            
        except BinanceAPIException as e:
            logger.error(f"Binance API Error: {e.status_code} - {e.message}")
            return None
        except Exception as e:
            logger.error(f"Error getting open orders: {str(e)}")
            return None
    
    def get_order_status(self, symbol, order_id):
        """
        Get status of a specific order
        
        Args:
            symbol: Trading pair symbol
            order_id: Order ID
            
        Returns:
            dict: Order information
        """
        try:
            symbol = symbol.upper()
            
            order = self.client.futures_get_order(
                symbol=symbol,
                orderId=order_id
            )
            
            logger.info(f"Order {order_id} status: {order['status']}")
            logger.debug(f"Order details: {json.dumps(order, indent=2)}")
            
            return order
            
        except BinanceAPIException as e:
            logger.error(f"Binance API Error: {e.status_code} - {e.message}")
            return None
        except Exception as e:
            logger.error(f"Error getting order status: {str(e)}")
            return None
    
    def get_account_balance(self):
        """
        Get account balance information
        
        Returns:
            dict: Account balance details
        """
        try:
            account = self.client.futures_account()
            
            total_balance = float(account.get('totalWalletBalance', 0))
            available_balance = float(account.get('availableBalance', 0))
            
            logger.info(f"Total Balance: {total_balance} USDT")
            logger.info(f"Available Balance: {available_balance} USDT")
            
            # Log asset details
            assets = account.get('assets', [])
            for asset in assets:
                if float(asset.get('walletBalance', 0)) > 0:
                    logger.info(f"{asset['asset']}: {asset['walletBalance']}")
            
            return account
            
        except BinanceAPIException as e:
            logger.error(f"Binance API Error: {e.status_code} - {e.message}")
            return None
        except Exception as e:
            logger.error(f"Error getting account balance: {str(e)}")
            return None
    
    def get_position_info(self, symbol=None):
        """
        Get position information
        
        Args:
            symbol: Trading pair symbol (optional)
            
        Returns:
            list: Position information
        """
        try:
            if symbol:
                symbol = symbol.upper()
                positions = self.client.futures_position_information(symbol=symbol)
            else:
                positions = self.client.futures_position_information()
            
            # Filter out positions with no quantity
            active_positions = [p for p in positions if float(p.get('positionAmt', 0)) != 0]
            
            if active_positions:
                logger.info(f"Found {len(active_positions)} active positions")
                for pos in active_positions:
                    logger.info(f"Symbol: {pos['symbol']}, Amount: {pos['positionAmt']}, "
                              f"Entry Price: {pos['entryPrice']}, "
                              f"Unrealized PnL: {pos['unRealizedProfit']}")
            else:
                logger.info("No active positions")
            
            return positions
            
        except BinanceAPIException as e:
            logger.error(f"Binance API Error: {e.status_code} - {e.message}")
            return None
        except Exception as e:
            logger.error(f"Error getting position info: {str(e)}")
            return None
