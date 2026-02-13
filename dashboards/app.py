from flask import Flask, render_template, jsonify
import json
import os
from datetime import datetime

app = Flask(__name__)

DATA_DIR = os.path.join(os.path.dirname(__file__), '..', 'data')

def load_json(filename):
    """Load JSON data file"""
    filepath = os.path.join(DATA_DIR, filename)
    if os.path.exists(filepath):
        with open(filepath, 'r') as f:
            return json.load(f)
    return {}

@app.route('/')
def dashboard():
    """Main trading dashboard"""
    # Load scan results
    scan_data = load_json('daily-scan.json')
    
    # Load portfolio data (if exists)
    portfolio = load_json('portfolio.json')
    
    return render_template('dashboard.html', 
                         scan=scan_data,
                         portfolio=portfolio,
                         now=datetime.now())

@app.route('/api/scan')
def api_scan():
    """API endpoint for scan results"""
    return jsonify(load_json('daily-scan.json'))

@app.route('/api/portfolio')
def api_portfolio():
    """API endpoint for portfolio data"""
    return jsonify(load_json('portfolio.json'))

@app.route('/scanner')
def scanner_page():
    """Scanner results page"""
    scan_data = load_json('daily-scan.json')
    return render_template('scanner.html', scan=scan_data)

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5050)