# Trading System Setup Guide

## Quick Start

### 1. Test the Scanner Manually
```bash
cd /home/taylor/.openclaw/workspace
python3 trading-system/scripts/simple_scanner.py
```

### 2. Add Daily Scanner Cron Job
Ask Gir: "Add a cron job to run the market scanner every weekday at 8:30 AM"

### 3. Check Results
- Scanner output: `trading-system/data/daily-scan.json`
- Ask Gir: "What stocks did the scanner find today?"

## Architecture Benefits

**Why This Approach Works:**
- ✅ No Telegram conflicts (all agents run via cron)
- ✅ Each component is independent
- ✅ Data persists in JSON files
- ✅ You interact only with Gir
- ✅ Can use any model for any task

## Growth Path

### Phase 1 (Now)
- Basic scanner finding opportunities
- Manual research via Gir

### Phase 2 (Next Week)
- Add automatic research on scanner picks
- Portfolio tracking
- Price alerts

### Phase 3 (Next Month)  
- Web dashboard
- Social sentiment
- Technical indicators
- Risk management

## Example Workflow

1. **Morning**: Scanner runs automatically
2. **You**: "Gir, what did the scanner find?"
3. **Gir**: Shows you the picks
4. **You**: "Research NVDA for me"
5. **Gir**: Spawns research agent, gets detailed analysis
6. **You**: Make trading decisions

## Adding More Features

Just tell Gir what you want:
- "Add a cron job to check for breakouts every 15 minutes"
- "Create a script to track my portfolio"
- "Build a dashboard to visualize everything"

Each feature = new script + new cron job. Simple!