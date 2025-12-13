"""
Web-based UI for Trading Bot
Modern web interface with real-time updates
"""
from flask import Flask, render_template, request, jsonify, session
from flask_cors import CORS
from trading_bot import BasicBot
from config import Config
from logger_config import logger
import json
import traceback
from datetime import datetime

app = Flask(__name__)
app.secret_key = 'your-secret-key-change-this'
CORS(app)

# Global bot instance
bot = None

def init_bot():
    """Initialize the trading bot"""
    global bot
    try:
        Config.validate()
        bot = BasicBot()
        return True, "Bot initialized successfully"
    except Exception as e:
        return False, str(e)

@app.route('/')
def index():
    """Render main page"""
    return render_template('index.html')

@app.route('/api/init', methods=['POST'])
def initialize():
    """Initialize bot"""
    success, message = init_bot()
    return jsonify({'success': success, 'message': message})

@app.route('/api/balance', methods=['GET'])
def get_balance():
    """Get account balance"""
    try:
        if not bot:
            return jsonify({'error': 'Bot not initialized'}), 400
        
        account = bot.get_account_balance()
        if account:
            return jsonify({
                'success': True,
                'balance': float(account.get('totalWalletBalance', 0)),
                'available': float(account.get('availableBalance', 0)),
                'pnl': float(account.get('totalUnrealizedProfit', 0))
            })
        return jsonify({'error': 'Failed to get balance'}), 500
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/price/<symbol>', methods=['GET'])
def get_price(symbol):
    """Get current price"""
    try:
        if not bot:
            return jsonify({'error': 'Bot not initialized'}), 400
        
        price = bot.get_current_price(symbol.upper())
        if price:
            # Get additional ticker info
            ticker = bot.client.futures_ticker(symbol=symbol.upper())
            return jsonify({
                'success': True,
                'symbol': symbol.upper(),
                'price': price,
                'change24h': float(ticker.get('priceChangePercent', 0)),
                'volume': float(ticker.get('volume', 0)),
                'high': float(ticker.get('highPrice', 0)),
                'low': float(ticker.get('lowPrice', 0))
            })
        return jsonify({'error': 'Failed to get price'}), 500
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/market-data', methods=['GET'])
def get_market_data():
    """Get market data for multiple symbols"""
    try:
        if not bot:
            return jsonify({'error': 'Bot not initialized'}), 400
        
        symbols = ['BTCUSDT', 'ETHUSDT', 'BNBUSDT', 'ADAUSDT', 'SOLUSDT', 'XRPUSDT']
        data = []
        
        for symbol in symbols:
            try:
                price = bot.get_current_price(symbol)
                ticker = bot.client.futures_ticker(symbol=symbol)
                if price:
                    data.append({
                        'symbol': symbol,
                        'price': price,
                        'change24h': float(ticker.get('priceChangePercent', 0)),
                        'volume': float(ticker.get('volume', 0))
                    })
            except:
                pass
        
        return jsonify({'success': True, 'data': data})
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/order/market', methods=['POST'])
def place_market_order():
    """Place market order"""
    try:
        if not bot:
            return jsonify({'error': 'Bot not initialized'}), 400
        
        data = request.json
        symbol = data.get('symbol', '').upper()
        side = data.get('side', '').upper()
        quantity = float(data.get('quantity', 0))
        
        if not symbol or not side or quantity <= 0:
            return jsonify({'error': 'Invalid parameters'}), 400
        
        result = bot.place_market_order(symbol, side, quantity)
        
        if result:
            return jsonify({
                'success': True,
                'order': {
                    'orderId': result.get('orderId'),
                    'symbol': result.get('symbol'),
                    'side': result.get('side'),
                    'type': result.get('type'),
                    'status': result.get('status'),
                    'quantity': result.get('origQty'),
                    'executedQty': result.get('executedQty'),
                    'avgPrice': result.get('avgPrice')
                }
            })
        return jsonify({'error': 'Failed to place order'}), 500
    except Exception as e:
        logger.error(f"Market order error: {traceback.format_exc()}")
        return jsonify({'error': str(e)}), 500

@app.route('/api/order/limit', methods=['POST'])
def place_limit_order():
    """Place limit order"""
    try:
        if not bot:
            return jsonify({'error': 'Bot not initialized'}), 400
        
        data = request.json
        symbol = data.get('symbol', '').upper()
        side = data.get('side', '').upper()
        quantity = float(data.get('quantity', 0))
        price = float(data.get('price', 0))
        
        if not symbol or not side or quantity <= 0 or price <= 0:
            return jsonify({'error': 'Invalid parameters'}), 400
        
        result = bot.place_limit_order(symbol, side, quantity, price)
        
        if result:
            return jsonify({
                'success': True,
                'order': {
                    'orderId': result.get('orderId'),
                    'symbol': result.get('symbol'),
                    'side': result.get('side'),
                    'type': result.get('type'),
                    'status': result.get('status'),
                    'quantity': result.get('origQty'),
                    'price': result.get('price')
                }
            })
        return jsonify({'error': 'Failed to place order'}), 500
    except Exception as e:
        logger.error(f"Limit order error: {traceback.format_exc()}")
        return jsonify({'error': str(e)}), 500

@app.route('/api/order/stop-limit', methods=['POST'])
def place_stop_limit_order():
    """Place stop-limit order"""
    try:
        if not bot:
            return jsonify({'error': 'Bot not initialized'}), 400
        
        data = request.json
        symbol = data.get('symbol', '').upper()
        side = data.get('side', '').upper()
        quantity = float(data.get('quantity', 0))
        stop_price = float(data.get('stopPrice', 0))
        limit_price = float(data.get('limitPrice', 0))
        
        if not symbol or not side or quantity <= 0 or stop_price <= 0 or limit_price <= 0:
            return jsonify({'error': 'Invalid parameters'}), 400
        
        result = bot.place_stop_limit_order(symbol, side, quantity, stop_price, limit_price)
        
        if result:
            return jsonify({
                'success': True,
                'order': {
                    'orderId': result.get('orderId'),
                    'symbol': result.get('symbol'),
                    'side': result.get('side'),
                    'type': result.get('type'),
                    'status': result.get('status'),
                    'quantity': result.get('origQty'),
                    'stopPrice': result.get('stopPrice'),
                    'price': result.get('price')
                }
            })
        return jsonify({'error': 'Failed to place order'}), 500
    except Exception as e:
        logger.error(f"Stop-limit order error: {traceback.format_exc()}")
        return jsonify({'error': str(e)}), 500

@app.route('/api/orders', methods=['GET'])
def get_orders():
    """Get open orders"""
    try:
        if not bot:
            return jsonify({'error': 'Bot not initialized'}), 400
        
        symbol = request.args.get('symbol', '').upper()
        orders = bot.get_open_orders(symbol if symbol else None)
        
        if orders is not None:
            return jsonify({
                'success': True,
                'orders': [{
                    'orderId': o.get('orderId'),
                    'symbol': o.get('symbol'),
                    'side': o.get('side'),
                    'type': o.get('type'),
                    'status': o.get('status'),
                    'quantity': o.get('origQty'),
                    'price': o.get('price'),
                    'stopPrice': o.get('stopPrice'),
                    'time': o.get('updateTime')
                } for o in orders]
            })
        return jsonify({'error': 'Failed to get orders'}), 500
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/order/cancel', methods=['POST'])
def cancel_order():
    """Cancel order"""
    try:
        if not bot:
            return jsonify({'error': 'Bot not initialized'}), 400
        
        data = request.json
        symbol = data.get('symbol', '').upper()
        order_id = data.get('orderId')
        
        if not symbol or not order_id:
            return jsonify({'error': 'Invalid parameters'}), 400
        
        result = bot.cancel_order(symbol, order_id)
        
        if result:
            return jsonify({'success': True, 'message': 'Order cancelled'})
        return jsonify({'error': 'Failed to cancel order'}), 500
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/positions', methods=['GET'])
def get_positions():
    """Get positions"""
    try:
        if not bot:
            return jsonify({'error': 'Bot not initialized'}), 400
        
        positions = bot.get_position_info()
        
        if positions:
            active = [p for p in positions if float(p.get('positionAmt', 0)) != 0]
            return jsonify({
                'success': True,
                'positions': [{
                    'symbol': p.get('symbol'),
                    'amount': p.get('positionAmt'),
                    'entryPrice': p.get('entryPrice'),
                    'markPrice': p.get('markPrice'),
                    'pnl': p.get('unRealizedProfit'),
                    'leverage': p.get('leverage')
                } for p in active]
            })
        return jsonify({'error': 'Failed to get positions'}), 500
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/klines/<symbol>', methods=['GET'])
def get_klines(symbol):
    """Get kline/candlestick data"""
    try:
        if not bot:
            return jsonify({'error': 'Bot not initialized'}), 400
        
        interval = request.args.get('interval', '1m')
        limit = int(request.args.get('limit', 100))
        
        klines = bot.client.futures_klines(
            symbol=symbol.upper(),
            interval=interval,
            limit=limit
        )
        
        return jsonify({
            'success': True,
            'data': klines
        })
    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    print("="*60)
    print("🚀 BINANCE FUTURES TRADING BOT - WEB UI")
    print("="*60)
    print("\n📡 Starting web server...")
    print("🌐 Open your browser and go to: http://localhost:5000")
    print("\n⚠️  Make sure your .env file is configured with API credentials")
    print("="*60 + "\n")
    
    app.run(debug=True, host='0.0.0.0', port=5000)
