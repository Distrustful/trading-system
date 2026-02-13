#!/usr/bin/env python3
"""
Simple stock scanner - finds volume spikes and price moves
Can be run manually or via OpenClaw cron
"""

import json
import sys
from datetime import datetime

# For now, use a simple watchlist
# Later can expand to full market scan
WATCHLIST = ['AAPL', 'MSFT', 'GOOGL', 'AMZN', 'NVDA', 'TSLA', 'META', 'SPY']

def scan_stocks():
    """Mock scanner - replace with real data source"""
    # In production, use yfinance, Alpha Vantage, or other API
    
    print(f"Scanning {len(WATCHLIST)} stocks...")
    
    results = []
    
    # Mock data for testing
    # Replace this with actual market data API calls
    for ticker in WATCHLIST:
        # Simulate finding interesting stocks
        import random
        if random.random() > 0.7:  # 30% chance of signal
            results.append({
                'ticker': ticker,
                'signal': random.choice(['volume_spike', 'breakout', 'dip_buy']),
                'strength': round(random.uniform(0.5, 1.0), 2),
                'timestamp': datetime.now().isoformat(),
                'notes': f"{ticker} showing interesting activity"
            })
    
    return results

def save_results(results):
    """Save scan results to JSON"""
    output_file = 'trading-system/data/daily-scan.json'
    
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