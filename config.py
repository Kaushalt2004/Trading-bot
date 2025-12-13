"""
Configuration management for the trading bot
"""
import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

class Config:
    """Configuration class for API credentials and settings"""
    
    # Binance API credentials
    API_KEY = os.getenv('BINANCE_API_KEY', '')
    API_SECRET = os.getenv('BINANCE_API_SECRET', '')
    
    # Binance Futures Testnet URL
    TESTNET_URL = 'https://testnet.binancefuture.com'
    
    # Logging configuration
    LOG_FILE = 'trading_bot.log'
    LOG_LEVEL = 'INFO'
    
    @staticmethod
    def validate():
        """Validate that required configuration is present"""
        if not Config.API_KEY or not Config.API_SECRET:
            raise ValueError(
                "API credentials not found. Please create a .env file with "
                "BINANCE_API_KEY and BINANCE_API_SECRET"
            )
        
        if Config.API_KEY == 'your_api_key_here' or Config.API_SECRET == 'your_api_secret_here':
            raise ValueError(
                "Please replace the placeholder API credentials in .env file with "
                "your actual Binance Testnet credentials"
            )
        
        return True
