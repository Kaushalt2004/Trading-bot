// Global state
let currentSide = { market: 'BUY', limit: 'BUY', stop: 'BUY' };
let priceUpdateIntervals = {};
let isInitialized = false;
let priceChart = null;
let currentSymbol = 'BTCUSDT';
let currentInterval = '1m';
let chartData = [];

// Initialize on page load
document.addEventListener('DOMContentLoaded', () => {
    initializeBot();
    setupEventListeners();
    setupTabs();
    setupChart();
    setupChartControls();
});

// Initialize bot
async function initializeBot() {
    try {
        const response = await fetch('/api/init', { method: 'POST' });
        const data = await response.json();
        
        if (data.success) {
            isInitialized = true;
            updateConnectionStatus(true);
            showToast('Bot initialized successfully', 'success');
            
            // Start data updates
            updateAccountData();
            updateMarketData();
            updateOrders();
            updatePositions();
            
            // Set intervals
            setInterval(updateAccountData, 5000);
            setInterval(updateMarketData, 10000);
            setInterval(updateOrders, 10000);
            setInterval(updatePositions, 15000);
            setInterval(() => updateChartData(currentSymbol, currentInterval), 60000);
            
            // Initial chart update
            updateChartData(currentSymbol, currentInterval);
        } else {
            updateConnectionStatus(false, data.message);
            showToast('Failed to initialize: ' + data.message, 'error');
        }
    } catch (error) {
        updateConnectionStatus(false, error.message);
        showToast('Connection error: ' + error.message, 'error');
    }
}

// Update connection status
function updateConnectionStatus(connected, message = '') {
    const statusEl = document.getElementById('connectionStatus');
    const dot = statusEl.querySelector('.status-dot');
    const text = statusEl.querySelector('.status-text');
    
    if (connected) {
        dot.style.background = '#10b981';
        text.textContent = 'Connected';
        text.style.color = '#10b981';
        statusEl.style.background = 'rgba(16, 185, 129, 0.1)';
    } else {
        dot.style.background = '#ef4444';
        text.textContent = message || 'Disconnected';
        text.style.color = '#ef4444';
        statusEl.style.background = 'rgba(239, 68, 68, 0.1)';
    }
}

// Update account data
async function updateAccountData() {
    try {
        const response = await fetch('/api/balance');
        const data = await response.json();
        
        if (data.success) {
            document.getElementById('totalBalance').textContent = `$${data.balance.toLocaleString('en-US', {minimumFractionDigits: 2, maximumFractionDigits: 2})}`;
            document.getElementById('availableBalance').textContent = `$${data.available.toLocaleString('en-US', {minimumFractionDigits: 2, maximumFractionDigits: 2})}`;
            
            const pnlEl = document.getElementById('unrealizedPnl');
            const pnlChangeEl = document.getElementById('pnlChange');
            
            pnlEl.textContent = `$${data.pnl.toLocaleString('en-US', {minimumFractionDigits: 2, maximumFractionDigits: 2})}`;
            
            if (data.pnl >= 0) {
                pnlEl.style.color = '#10b981';
                pnlChangeEl.classList.add('positive');
                pnlChangeEl.classList.remove('negative');
            } else {
                pnlEl.style.color = '#ef4444';
                pnlChangeEl.classList.add('negative');
                pnlChangeEl.classList.remove('positive');
            }
        }
    } catch (error) {
        console.error('Failed to update account data:', error);
    }
}

// Update market data
async function updateMarketData() {
    try {
        const response = await fetch('/api/market-data');
        const data = await response.json();
        
        if (data.success) {
            const marketList = document.getElementById('marketList');
            marketList.innerHTML = '';
            
            data.data.forEach(item => {
                const marketItem = document.createElement('div');
                marketItem.className = 'market-item';
                marketItem.onclick = () => selectSymbol(item.symbol);
                
                const changeClass = item.change24h >= 0 ? 'positive' : 'negative';
                const changeSymbol = item.change24h >= 0 ? '▲' : '▼';
                
                marketItem.innerHTML = `
                    <div class="market-symbol">${item.symbol}</div>
                    <div class="market-price">$${item.price.toLocaleString('en-US', {minimumFractionDigits: 2, maximumFractionDigits: 2})}</div>
                    <div class="market-change ${changeClass}">${changeSymbol} ${Math.abs(item.change24h).toFixed(2)}%</div>
                `;
                
                marketList.appendChild(marketItem);
            });
        }
    } catch (error) {
        console.error('Failed to update market data:', error);
    }
}

// Select symbol
function selectSymbol(symbol) {
    currentSymbol = symbol;
    
    // Update chart
    updateChartData(symbol, currentInterval);
    
    // Update form inputs
    const activeTab = document.querySelector('.tab.active').dataset.tab;
    const symbolInput = document.getElementById(`${activeTab}Symbol`);
    if (symbolInput) {
        symbolInput.value = symbol;
        updatePrice(activeTab, symbol);
    }
}

// Update price for symbol
async function updatePrice(tab, symbol) {
    try {
        const response = await fetch(`/api/price/${symbol}`);
        const data = await response.json();
        
        if (data.success) {
            const priceDisplay = document.getElementById(`${tab}Price`);
            if (priceDisplay) {
                const priceValue = priceDisplay.querySelector('.price-value');
                priceValue.textContent = `$${data.price.toLocaleString('en-US', {minimumFractionDigits: 2, maximumFractionDigits: 2})}`;
                
                // Update estimate for market orders
                if (tab === 'market') {
                    const quantity = parseFloat(document.getElementById('marketQuantity').value) || 0;
                    const estimate = data.price * quantity;
                    document.querySelector('#marketEstimate span').textContent = `$${estimate.toLocaleString('en-US', {minimumFractionDigits: 2, maximumFractionDigits: 2})}`;
                }
            }
        }
    } catch (error) {
        console.error('Failed to update price:', error);
    }
}

// Setup event listeners
function setupEventListeners() {
    // Side buttons
    document.querySelectorAll('.btn-side').forEach(btn => {
        btn.addEventListener('click', function() {
            const parent = this.closest('.button-group');
            parent.querySelectorAll('.btn-side').forEach(b => b.classList.remove('active'));
            this.classList.add('active');
            
            const tab = this.closest('.tab-content').id.replace('Tab', '');
            currentSide[tab] = this.dataset.side.toUpperCase();
        });
    });
    
    // Market order form
    document.getElementById('marketOrderForm').addEventListener('submit', handleMarketOrder);
    
    // Limit order form
    document.getElementById('limitOrderForm').addEventListener('submit', handleLimitOrder);
    
    // Stop order form
    document.getElementById('stopOrderForm').addEventListener('submit', handleStopOrder);
    
    // Refresh orders button
    document.getElementById('refreshOrders').addEventListener('click', updateOrders);
    
    // Symbol input changes
    ['market', 'limit', 'stop'].forEach(tab => {
        const input = document.getElementById(`${tab}Symbol`);
        if (input) {
            input.addEventListener('change', () => {
                updatePrice(tab, input.value);
            });
        }
    });
    
    // Quantity input for market order
    document.getElementById('marketQuantity').addEventListener('input', () => {
        const symbol = document.getElementById('marketSymbol').value;
        if (symbol) updatePrice('market', symbol);
    });
}

// Setup tabs
function setupTabs() {
    document.querySelectorAll('.tab').forEach(tab => {
        tab.addEventListener('click', function() {
            const tabName = this.dataset.tab;
            
            // Update active tab
            document.querySelectorAll('.tab').forEach(t => t.classList.remove('active'));
            this.classList.add('active');
            
            // Update active content
            document.querySelectorAll('.tab-content').forEach(c => c.classList.remove('active'));
            document.getElementById(`${tabName}Tab`).classList.add('active');
            
            // Update price for this tab
            const symbolInput = document.getElementById(`${tabName}Symbol`);
            if (symbolInput && symbolInput.value) {
                updatePrice(tabName, symbolInput.value);
            }
        });
    });
}

// Handle market order
async function handleMarketOrder(e) {
    e.preventDefault();
    
    const symbol = document.getElementById('marketSymbol').value.toUpperCase();
    const side = currentSide.market;
    const quantity = parseFloat(document.getElementById('marketQuantity').value);
    
    if (!symbol || !quantity) {
        showToast('Please fill all fields', 'error');
        return;
    }
    
    showLoading(true);
    
    try {
        const response = await fetch('/api/order/market', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ symbol, side, quantity })
        });
        
        const data = await response.json();
        
        if (data.success) {
            showToast(`Market order executed: ${side} ${quantity} ${symbol}`, 'success');
            document.getElementById('marketOrderForm').reset();
            updateAccountData();
            updateOrders();
            updatePositions();
        } else {
            showToast('Order failed: ' + data.error, 'error');
        }
    } catch (error) {
        showToast('Error: ' + error.message, 'error');
    } finally {
        showLoading(false);
    }
}

// Handle limit order
async function handleLimitOrder(e) {
    e.preventDefault();
    
    const symbol = document.getElementById('limitSymbol').value.toUpperCase();
    const side = currentSide.limit;
    const quantity = parseFloat(document.getElementById('limitQuantity').value);
    const price = parseFloat(document.getElementById('limitPriceInput').value);
    
    if (!symbol || !quantity || !price) {
        showToast('Please fill all fields', 'error');
        return;
    }
    
    showLoading(true);
    
    try {
        const response = await fetch('/api/order/limit', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ symbol, side, quantity, price })
        });
        
        const data = await response.json();
        
        if (data.success) {
            showToast(`Limit order placed: ${side} ${quantity} ${symbol} @ $${price}`, 'success');
            document.getElementById('limitOrderForm').reset();
            updateOrders();
        } else {
            showToast('Order failed: ' + data.error, 'error');
        }
    } catch (error) {
        showToast('Error: ' + error.message, 'error');
    } finally {
        showLoading(false);
    }
}

// Handle stop order
async function handleStopOrder(e) {
    e.preventDefault();
    
    const symbol = document.getElementById('stopSymbol').value.toUpperCase();
    const side = currentSide.stop;
    const quantity = parseFloat(document.getElementById('stopQuantity').value);
    const stopPrice = parseFloat(document.getElementById('stopPriceInput').value);
    const limitPrice = parseFloat(document.getElementById('stopLimitPriceInput').value);
    
    if (!symbol || !quantity || !stopPrice || !limitPrice) {
        showToast('Please fill all fields', 'error');
        return;
    }
    
    showLoading(true);
    
    try {
        const response = await fetch('/api/order/stop-limit', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ symbol, side, quantity, stopPrice, limitPrice })
        });
        
        const data = await response.json();
        
        if (data.success) {
            showToast(`Stop-limit order placed: ${side} ${quantity} ${symbol}`, 'success');
            document.getElementById('stopOrderForm').reset();
            updateOrders();
        } else {
            showToast('Order failed: ' + data.error, 'error');
        }
    } catch (error) {
        showToast('Error: ' + error.message, 'error');
    } finally {
        showLoading(false);
    }
}

// Update orders
async function updateOrders() {
    try {
        const response = await fetch('/api/orders');
        consupdateQuickStats(data.orders, null);
            t data = await response.json();
        
        const ordersList = document.getElementById('ordersList');
        
        if (data.success && data.orders.length > 0) {
            ordersList.innerHTML = '';
            
            data.orders.forEach(order => {
                const orderItem = document.createElement('div');
                orderItem.className = 'order-item';
                
                const sideClass = order.side === 'BUY' ? 'positive' : 'negative';
                
                orderItem.innerHTML = `
                    <div class="order-header">
                        <span class="order-symbol">${order.symbol}</span>
                        <span class="order-type ${sideClass}">${order.type} ${order.side}</span>
                    </div>
                    <div class="order-details">
                        Qty: ${order.quantity}<br>
                        ${order.price ? `Price: $${parseFloat(order.price).toFixed(2)}` : ''}
                        ${order.stopPrice ? `Stop: $${parseFloat(order.stopPrice).toFixed(2)}` : ''}
                    </div>
                    <div class="order-actions">
                        <button class="btn-cancel" onclick="cancelOrder('${order.symbol}', ${order.orderId})">Cancel</button>
                    </div>
                `;
                
                ordersList.appendChild(orderItem);
            });
        } else {
            ordersList.innerHTML = '<div class="no-data">No open orders</div>';
        }
    } catch (error) {
        console.error('Failed to update orders:', error);
    }
}

// Cancel order
async function cancelOrder(symbol, orderId) {
    if (!confirm(`Cancel order ${orderId} for ${symbol}?`)) return;
    
    showLoading(true);
    
    try {
        const response = await fetch('/api/order/cancel', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ symbol, orderId })
        });
        
        const data = await response.json();
        
        if (data.success) {
            showToast('Order cancelled successfully', 'success');
            updateOrders();
        } else {
            showToast('Failed to cancel order: ' + data.error, 'error');
        }
    } catch (error) {
        showToast('Error: ' + error.message, 'error');
    } finally {
        showLoading(false);
    }
}

// Update positions
async function updatePositions() {
    try {
        const response = await fetch('/api/positions');
        const data = await response.json();
        
        const positionsList = document.getElementById('positionsList');
        
        if (data.success && data.positions.length > 0) {
            updateQuickStats(null, data.positions);
            positionsList.innerHTML = '';
            
            data.positions.forEach(pos => {
                const posItem = document.createElement('div');
                posItem.className = 'position-item';
                
                const pnl = parseFloat(pos.pnl);
                const pnlClass = pnl >= 0 ? 'positive' : 'negative';
                
                posItem.innerHTML = `
                    <div class="position-symbol">${pos.symbol}</div>
                    <div class="position-details">
                        Amount: ${pos.amount}<br>
                        Entry: $${parseFloat(pos.entryPrice).toFixed(2)}<br>
                        Mark: $${parseFloat(pos.markPrice).toFixed(2)}
                    </div>
                    <div class="position-pnl ${pnlClass}">
                        PnL: $${pnl.toFixed(2)}
                    </div>
                `;
                
                positionsList.appendChild(posItem);
            });
        } else {
            positionsList.innerHTML = '<div class="no-data">No open positions</div>';
        }
    } catch (error) {
        console.error('Failed to update positions:', error);
    }
}

// Show toast notification
function showToast(message, type = 'info') {
    const container = document.getElementById('toastContainer');
    const toast = document.createElement('div');
    toast.className = `toast ${type}`;
    toast.textContent = message;
    
    container.appendChild(toast);
    
    setTimeout(() => {
        toast.style.animation = 'slideIn 0.3s reverse';
        setTimeout(() => toast.remove(), 300);
    }, 3000);
}

// Show/hide loading overlay
function showLoading(show) {
    const overlay = document.getElementById('loadingOverlay');
    if (show) {
        overlay.classList.add('active');
    } else {
        overlay.classList.remove('active');
    }
}

// Setup chart
function setupChart() {
    const ctx = document.getElementById('priceChart').getContext('2d');
    
    priceChart = new Chart(ctx, {
        type: 'line',
        data: {
            labels: [],
            datasets: [{
                label: 'Price',
                data: [],
                borderColor: '#0ea5e9',
                backgroundColor: 'rgba(14, 165, 233, 0.1)',
                borderWidth: 2,
                fill: true,
                tension: 0.4,
                pointRadius: 0,
                pointHoverRadius: 6,
                pointHoverBackgroundColor: '#0ea5e9',
                pointHoverBorderColor: '#fff',
                pointHoverBorderWidth: 2
            }]
        },
        options: {
            responsive: true,
            maintainAspectRatio: false,
            interaction: {
                intersect: false,
                mode: 'index'
            },
            plugins: {
                legend: {
                    display: false
                },
                tooltip: {
                    backgroundColor: 'rgba(30, 41, 59, 0.95)',
                    titleColor: '#f1f5f9',
                    bodyColor: '#f1f5f9',
                    borderColor: '#334155',
                    borderWidth: 1,
                    padding: 12,
                    displayColors: false,
                    callbacks: {
                        label: function(context) {
                            return 'Price: $' + context.parsed.y.toLocaleString('en-US', {
                                minimumFractionDigits: 2,
                                maximumFractionDigits: 2
                            });
                        }
                    }
                }
            },
            scales: {
                x: {
                    grid: {
                        color: 'rgba(255, 255, 255, 0.05)',
                        drawBorder: false
                    },
                    ticks: {
                        color: '#94a3b8',
                        maxRotation: 0,
                        autoSkip: true,
                        maxTicksLimit: 8
                    }
                },
                y: {
                    position: 'right',
                    grid: {
                        color: 'rgba(255, 255, 255, 0.05)',
                        drawBorder: false
                    },
                    ticks: {
                        color: '#94a3b8',
                        callback: function(value) {
                            return '$' + value.toLocaleString('en-US', {
                                minimumFractionDigits: 0,
                                maximumFractionDigits: 0
                            });
                        }
                    }
                }
            }
        }
    });
}

// Setup chart controls
function setupChartControls() {
    document.querySelectorAll('.chart-btn').forEach(btn => {
        btn.addEventListener('click', function() {
            document.querySelectorAll('.chart-btn').forEach(b => b.classList.remove('active'));
            this.classList.add('active');
            currentInterval = this.dataset.interval;
            updateChartData(currentSymbol, currentInterval);
        });
    });
}

// Update chart data
async function updateChartData(symbol, interval) {
    try {
        // Fetch kline data from Binance
        const response = await fetch(`https://testnet.binancefuture.com/fapi/v1/klines?symbol=${symbol}&interval=${interval}&limit=100`);
        const klines = await response.json();
        
        if (klines && klines.length > 0) {
            const labels = [];
            const prices = [];
            
            klines.forEach(kline => {
                const time = new Date(kline[0]);
                labels.push(time.toLocaleTimeString('en-US', { 
                    hour: '2-digit', 
                    minute: '2-digit',
                    hour12: false 
                }));
                prices.push(parseFloat(kline[4])); // Close price
            });
            
            priceChart.data.labels = labels;
            priceChart.data.datasets[0].data = prices;
            priceChart.update('none');
            
            // Update chart header
            const currentPrice = prices[prices.length - 1];
            const previousPrice = prices[prices.length - 2];
            const change = ((currentPrice - previousPrice) / previousPrice * 100);
            
            document.getElementById('chartSymbol').textContent = symbol;
            document.getElementById('chartPrice').textContent = `$${currentPrice.toLocaleString('en-US', {
                minimumFractionDigits: 2,
                maximumFractionDigits: 2
            })}`;
            
            const changeEl = document.getElementById('chartChange');
            changeEl.textContent = `${change >= 0 ? '+' : ''}${change.toFixed(2)}%`;
            changeEl.className = 'price-change ' + (change >= 0 ? 'positive' : 'negative');
        }
    } catch (error) {
        console.error('Failed to update chart:', error);
    }
}

// Update quick stats
function updateQuickStats(orders, positions) {
    document.getElementById('activeOrders').textContent = orders ? orders.length : 0;
    document.getElementById('activePositions').textContent = positions ? positions.length : 0;
}
