"""
Quick setup and test script for the trading bot
This script helps verify your installation and configuration
"""
import sys

def check_python_version():
    """Check if Python version is compatible"""
    version = sys.version_info
    if version.major < 3 or (version.major == 3 and version.minor < 7):
        print("❌ Python 3.7 or higher is required")
        print(f"Current version: {version.major}.{version.minor}.{version.micro}")
        return False
    print(f"✓ Python version: {version.major}.{version.minor}.{version.micro}")
    return True

def check_dependencies():
    """Check if required packages are installed"""
    required = {
        'binance': 'python-binance',
        'dotenv': 'python-dotenv',
        'colorama': 'colorama'
    }
    
    missing = []
    for module, package in required.items():
        try:
            __import__(module)
            print(f"✓ {package} installed")
        except ImportError:
            print(f"❌ {package} not found")
            missing.append(package)
    
    if missing:
        print(f"\nMissing packages: {', '.join(missing)}")
        print("Install with: pip install -r requirements.txt")
        return False
    return True

def check_env_file():
    """Check if .env file exists and is configured"""
    import os
    
    if not os.path.exists('.env'):
        print("❌ .env file not found")
        print("Create it from .env.example: copy .env.example .env")
        return False
    
    print("✓ .env file found")
    
    from dotenv import load_dotenv
    load_dotenv()
    
    api_key = os.getenv('BINANCE_API_KEY', '')
    api_secret = os.getenv('BINANCE_API_SECRET', '')
    
    if not api_key or not api_secret:
        print("❌ API credentials not set in .env file")
        return False
    
    if api_key == 'your_api_key_here' or api_secret == 'your_api_secret_here':
        print("❌ Please replace placeholder credentials in .env file")
        print("Get your credentials from: https://testnet.binancefuture.com")
        return False
    
    print("✓ API credentials configured")
    return True

def test_connection():
    """Test connection to Binance Testnet"""
    try:
        from trading_bot import BasicBot
        print("\nTesting connection to Binance Testnet...")
        
        bot = BasicBot()
        print("✓ Connection successful!")
        
        # Get balance
        bot.get_account_balance()
        print("✓ Account accessible")
        
        return True
        
    except Exception as e:
        print(f"❌ Connection failed: {str(e)}")
        return False

def main():
    """Run all checks"""
    print("="*60)
    print("TRADING BOT SETUP VERIFICATION")
    print("="*60)
    print()
    
    all_checks = True
    
    # Check Python version
    print("1. Checking Python version...")
    if not check_python_version():
        all_checks = False
    print()
    
    # Check dependencies
    print("2. Checking dependencies...")
    if not check_dependencies():
        all_checks = False
        print("\nPlease install dependencies first, then run this script again.")
        return 1
    print()
    
    # Check .env file
    print("3. Checking configuration...")
    if not check_env_file():
        all_checks = False
        print("\nPlease configure your .env file, then run this script again.")
        return 1
    print()
    
    # Test connection
    print("4. Testing Binance connection...")
    if not test_connection():
        all_checks = False
    print()
    
    # Final result
    print("="*60)
    if all_checks:
        print("✓ ALL CHECKS PASSED!")
        print("\nYou're ready to use the trading bot!")
        print("Run: python main.py")
    else:
        print("❌ SOME CHECKS FAILED")
        print("\nPlease fix the issues above and try again.")
    print("="*60)
    
    return 0 if all_checks else 1

if __name__ == "__main__":
    sys.exit(main())
