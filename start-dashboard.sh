#!/bin/bash
# Start Trading Dashboard

cd "$(dirname "$0")/dashboards"

echo "Starting Trading Dashboard on http://localhost:5001"
echo "Press Ctrl+C to stop"

# Create initial data files if they don't exist
mkdir -p ../data
if [ ! -f ../data/portfolio.json ]; then
    echo '{"positions": [], "cash": 100000, "total_value": 100000}' > ../data/portfolio.json
fi

if [ ! -f ../data/alerts.json ]; then
    echo '{"alerts": []}' > ../data/alerts.json
fi

# Start Flask app
python3 app.py