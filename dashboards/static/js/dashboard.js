// Trading Dashboard JavaScript

// Update data every 30 seconds
const UPDATE_INTERVAL = 30000;

// Initialize
document.addEventListener('DOMContentLoaded', () => {
    loadAllData();
    setInterval(loadAllData, UPDATE_INTERVAL);
    updateMarketStatus();
});

async function loadAllData() {
    await Promise.all([
        loadScannerResults(),
        loadPortfolio(),
        loadAlerts()
    ]);
    updateLastUpdate();
}

async function loadScannerResults() {
    try {
        const response = await fetch('/api/scanner');
        const data = await response.json();
        
        const container = document.getElementById('scanner-results');
        
        if (data.error) {
            container.innerHTML = `<p class="error">Error: ${data.error}</p>`;
            return;
        }
        
        if (!data.results || data.results.length === 0) {
            container.innerHTML = '<p>No signals found in last scan</p>';
            return;
        }
        
        container.innerHTML = data.results.map(signal => `
            <div class="signal-item">
                <div>
                    <span class="ticker">${signal.ticker}</span>
                    <span class="signal-type">${signal.signal}</span>
                </div>
                <div>
                    <span class="signal-strength">Strength: ${signal.strength}</span>
                </div>
            </div>
        `).join('');
        
        // Update scan time
        if (data.scan_time) {
            const scanTime = new Date(data.scan_time);
            const timeAgo = getTimeAgo(scanTime);
            container.innerHTML = `<p style="font-size: 0.9rem; color: #888; margin-bottom: 10px;">Scanned ${timeAgo}</p>` + container.innerHTML;
        }
    } catch (error) {
        console.error('Error loading scanner results:', error);
    }
}

async function loadPortfolio() {
    try {
        const response = await fetch('/api/portfolio');
        const data = await response.json();
        
        if (data.error) {
            console.error('Portfolio error:', data.error);
            return;
        }
        
        // Update summary
        document.getElementById('total-value').textContent = formatCurrency(data.total_value || 0);
        document.getElementById('cash-balance').textContent = formatCurrency(data.cash || 0);
        
        const dailyPnl = data.daily_pnl || 0;
        const pnlElement = document.getElementById('daily-pnl');
        pnlElement.textContent = formatCurrency(dailyPnl);
        pnlElement.className = dailyPnl >= 0 ? 'pnl positive' : 'pnl negative';
        
        // Update positions
        const positionsContainer = document.getElementById('positions-list');
        if (!data.positions || data.positions.length === 0) {
            positionsContainer.innerHTML = '<p>No open positions</p>';
            return;
        }
        
        positionsContainer.innerHTML = data.positions.map(pos => `
            <div class="position-item">
                <strong>${pos.ticker}</strong> - ${pos.shares} shares @ ${formatCurrency(pos.entry_price)}
                <br>Current: ${formatCurrency(pos.current_price)} 
                <span class="${pos.pnl >= 0 ? 'positive' : 'negative'}">(${pos.pnl >= 0 ? '+' : ''}${formatCurrency(pos.pnl)})</span>
            </div>
        `).join('');
    } catch (error) {
        console.error('Error loading portfolio:', error);
    }
}

async function loadAlerts() {
    try {
        const response = await fetch('/api/alerts');
        const data = await response.json();
        
        const container = document.getElementById('alerts-list');
        if (!data.alerts || data.alerts.length === 0) {
            container.innerHTML = '<p>No active alerts</p>';
            return;
        }
        
        container.innerHTML = data.alerts.map(alert => `
            <div class="alert-item">
                <strong>${alert.ticker}</strong> - ${alert.type}: ${alert.condition}
            </div>
        `).join('');
    } catch (error) {
        console.error('Error loading alerts:', error);
    }
}

async function runScanner() {
    showStatus('Running scanner...', 'info');
    
    try {
        const response = await fetch('/api/run-scanner', {
            method: 'POST'
        });
        const data = await response.json();
        
        if (data.success) {
            showStatus('Scanner completed!', 'success');
            await loadScannerResults();
        } else {
            showStatus(`Scanner failed: ${data.error}`, 'error');
        }
    } catch (error) {
        showStatus('Error running scanner', 'error');
        console.error(error);
    }
}

async function addToWatchlist() {
    const ticker = document.getElementById('ticker-input').value.toUpperCase();
    if (!ticker) {
        showStatus('Please enter a ticker', 'error');
        return;
    }
    
    try {
        const response = await fetch('/api/add-to-watchlist', {
            method: 'POST',
            headers: {'Content-Type': 'application/json'},
            body: JSON.stringify({ticker})
        });
        const data = await response.json();
        
        if (data.success) {
            showStatus(`Added ${ticker} to watchlist`, 'success');
            document.getElementById('ticker-input').value = '';
            // TODO: Refresh watchlist display
        }
    } catch (error) {
        showStatus('Error adding to watchlist', 'error');
    }
}

async function researchStock() {
    const ticker = document.getElementById('ticker-input').value.toUpperCase();
    if (!ticker) {
        showStatus('Please enter a ticker', 'error');
        return;
    }
    
    showStatus(`Researching ${ticker}... (Ask Gir in Telegram)`, 'info');
    // Research happens through Telegram/Gir
}

function updateMarketStatus() {
    const now = new Date();
    const hours = now.getHours();
    const minutes = now.getMinutes();
    const day = now.getDay();
    
    let status = 'Closed';
    
    // Simple market hours check (Eastern time approximation)
    if (day >= 1 && day <= 5) {  // Monday-Friday
        const marketTime = hours + (now.getTimezoneOffset() / 60) - 5; // Convert to ET
        if (marketTime >= 9.5 && marketTime < 16) {
            status = 'Open';
        } else if (marketTime >= 4 && marketTime < 9.5) {
            status = 'Pre-Market';
        } else if (marketTime >= 16 && marketTime < 20) {
            status = 'After-Hours';
        }
    }
    
    document.getElementById('market-status').textContent = `Market: ${status}`;
}

function updateLastUpdate() {
    document.getElementById('last-update').textContent = `Last Update: ${new Date().toLocaleTimeString()}`;
}

function formatCurrency(amount) {
    return new Intl.NumberFormat('en-US', {
        style: 'currency',
        currency: 'USD'
    }).format(amount);
}

function getTimeAgo(date) {
    const seconds = Math.floor((new Date() - date) / 1000);
    
    if (seconds < 60) return `${seconds} seconds ago`;
    if (seconds < 3600) return `${Math.floor(seconds / 60)} minutes ago`;
    if (seconds < 86400) return `${Math.floor(seconds / 3600)} hours ago`;
    return `${Math.floor(seconds / 86400)} days ago`;
}

function showStatus(message, type = 'info') {
    const statusElement = document.getElementById('status-message');
    statusElement.textContent = message;
    statusElement.className = `status-message ${type}`;
    statusElement.style.display = 'block';
    
    setTimeout(() => {
        statusElement.style.display = 'none';
    }, 3000);
}