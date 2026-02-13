#!/usr/bin/env python3
"""
Simple stock scanner - finds volume spikes and price moves
Uses Yahoo Finance (yfinance) for real market data
"""

import json
import sys
from datetime import datetime

try:
    import yfinance as yf
    YFINANCE_AVAILABLE = True
except ImportError:
    YFINANCE_AVAILABLE = False
    print("Warning: yfinance not installed. Install with: pip3 install yfinance")

# Watchlist of stocks to monitor
# Mix of: Big tech, trending/meme stocks, ETFs, crypto-adjacent, EVs, energy
WATCHLIST = [
    # Big Tech
    'AAPL', 'MSFT', 'GOOGL', 'AMZN', 'NVDA', 'META', 'TSLA', 'NFLX',
    # Trending/Meme/Momentum
    'GME', 'AMC', 'PLTR', 'COIN', 'HOOD', 'SOFI', 'RIOT', 'MARA',
    # Top Movers (Research Agent Findings)
    'RIVN',  # +26.6% - EV leader
    'CLF',   # #1 on StockTwits - steel drama
    'RIG',   # Oil services acquisition
    'MGA',   # +18.9% - auto parts
    'FSLY',  # +13.8% - cloud bounce
    'CELH',  # Functional beverages
    'DKNG',  # Online gambling
    'PINS',  # Social media (down big)
    # Semis/AI
    'AMD', 'AVGO', 'INTC', 'ARM',
    # Crypto/Blockchain
    'MSTR', 'HOOD', 'COIN',
    # ETFs
    'SPY', 'QQQ', 'IWM', 'ARKK'
]

def scan_stocks():
    """Scan stocks for trading signals using real market data"""
    
    if not YFINANCE_AVAILABLE:
        print("yfinance not available, using mock data...")
        return scan_mock()
    
    print(f"Scanning {len(WATCHLIST)} stocks with Yahoo Finance...")
    
    results = []
    
    for ticker in WATCHLIST:
        try:
            stock = yf.Ticker(ticker)
            hist = stock.history(period="5d")
            
            if len(hist) < 2:
                continue
            
            # Current and previous day data
            current = hist.iloc[-1]
            previous = hist.iloc[-2]
            avg_volume = hist['Volume'].mean()
            
            current_price = current['Close']
            current_volume = current['Volume']
            prev_close = previous['Close']
            
            # Calculate signals
            price_change = ((current_price - prev_close) / prev_close) * 100
            volume_ratio = current_volume / avg_volume if avg_volume > 0 else 0
            
            # Signal detection (lowered thresholds for testing)
            signals = []
            
            # Volume spike (1.3x average - lowered for testing)
            if volume_ratio > 1.3:
                signals.append(('volume_spike', min(volume_ratio / 3, 1.0)))
            
            # Price breakout (>2% gain with volume - lowered)
            if price_change > 2 and volume_ratio > 1.1:
                signals.append(('breakout', min(price_change / 5, 1.0)))
            
            # Dip buy opportunity (>3% drop, volume - lowered)
            if price_change < -3 and volume_ratio > 1.2:
                signals.append(('dip_buy', min(abs(price_change) / 5, 1.0)))
            
            # RSI-based oversold (if we calculated RSI)
            if abs(price_change) > 1.5:
                signals.append(('momentum', min(abs(price_change) / 5, 1.0)))
            
            # Add best signal if any found
            if signals:
                best_signal = max(signals, key=lambda x: x[1])
                results.append({
                    'ticker': ticker,
                    'price': round(current_price, 2),
                    'change_pct': round(price_change, 2),
                    'signal': best_signal[0],
                    'strength': round(best_signal[1], 2),
                    'volume_ratio': round(volume_ratio, 2),
                    'timestamp': datetime.now().isoformat(),
                    'notes': f"Price: ${current_price:.2f} ({price_change:+.2f}%), Vol: {volume_ratio:.1f}x avg"
                })
                
        except Exception as e:
            print(f"Error scanning {ticker}: {e}")
            continue
    
    # Sort by strength
    results.sort(key=lambda x: x['strength'], reverse=True)
    return results

def scan_mock():
    """Mock scanner for testing without API"""
    import random
    
    print(f"Scanning {len(WATCHLIST)} stocks (MOCK DATA)...")
    results = []
    
    for ticker in WATCHLIST:
        if random.random() > 0.7:
            results.append({
                'ticker': ticker,
                'price': round(random.uniform(50, 500), 2),
                'change_pct': round(random.uniform(-5, 5), 2),
                'signal': random.choice(['volume_spike', 'breakout', 'dip_buy']),
                'strength': round(random.uniform(0.5, 1.0), 2),
                'volume_ratio': round(random.uniform(1.5, 3.0), 2),
                'timestamp': datetime.now().isoformat(),
                'notes': f"{ticker} showing interesting activity (MOCK)"
            })
    
    return results

def save_results(results):
    """Save scan results to JSON"""
    import os
    script_dir = os.path.dirname(os.path.abspath(__file__))
    output_file = os.path.join(script_dir, '..', 'data', 'daily-scan.json')
    
    with open(output_file, 'w') as f:
        json.dump({
            'scan_time': datetime.now().isoformat(),
            'stocks_scanned': len(WATCHLIST),
            'signals_found': len(results),
            'results': results
        }, f, indent=2)
    
    print(f"Found {len(results)} signals")
    print(f"Results saved to {output_file}")
    
    # Also print summary for agent to read
    if results:
        print("\nTop signals:")
        for r in results[:3]:
            print(f"- {r['ticker']}: {r['signal']} (strength: {r['strength']})")

if __name__ == "__main__":
    results = scan_stocks()
    save_results(results)