#!/bin/bash

# Zenith Steels Multi-Agent Assistant - Quick Start Script

echo "=========================================="
echo "Zenith Steels Multi-Agent Assistant"
echo "Quick Start Setup"
echo "=========================================="
echo ""

# Check if Python is installed
if ! command -v python3 &> /dev/null; then
    echo "❌ Python 3 is not installed. Please install Python 3.8 or higher."
    exit 1
fi

echo "✓ Python 3 found"

# Check if pip is installed
if ! command -v pip3 &> /dev/null; then
    echo "❌ pip3 is not installed. Please install pip3."
    exit 1
fi

echo "✓ pip3 found"
echo ""

# Install dependencies
echo "Installing dependencies..."
pip3 install -r requirements.txt

if [ $? -eq 0 ]; then
    echo "✓ Dependencies installed successfully"
else
    echo "❌ Failed to install dependencies"
    exit 1
fi

echo ""
echo "=========================================="
echo "Setup Complete!"
echo "=========================================="
echo ""
echo "To start using Zenith Steels Assistant:"
echo ""
echo "1. Start the Backend Server:"
echo "   cd backend && python app.py"
echo ""
echo "2. In another terminal, open the Frontend:"
echo "   cd frontend"
echo "   # Then open index.html in your browser"
echo ""
echo "   OR use Python server:"
echo "   python -m http.server 8000"
echo "   # Then visit http://localhost:8000"
echo ""
echo "=========================================="
