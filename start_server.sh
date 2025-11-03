#!/bin/bash

# Background Remover Web App Launcher
# Simple script to start the Flask server

echo ""
echo "═══════════════════════════════════════════════════════════"
echo "  🎨 Background Remover Web App"
echo "═══════════════════════════════════════════════════════════"
echo ""

# Navigate to script directory
cd "$(dirname "$0")"

# Check if venv exists
if [ ! -d "venv" ]; then
    echo "❌ Virtual environment not found!"
    echo "Please run: python3 -m venv venv && source venv/bin/activate && pip install -r requirements.txt"
    exit 1
fi

# Activate virtual environment
echo "🔧 Activating virtual environment..."
source venv/bin/activate

# Check if Flask is installed
if ! python -c "import flask" 2>/dev/null; then
    echo "❌ Flask not installed!"
    echo "Installing dependencies..."
    pip install -r requirements.txt
fi

echo "✓ Environment ready!"
echo ""
echo "🚀 Starting Flask server..."
echo ""
echo "═══════════════════════════════════════════════════════════"
echo ""

# Start the Flask app
python app.py

