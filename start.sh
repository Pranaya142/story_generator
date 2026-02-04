#!/bin/bash

echo "🚀 AI Story Generator - Quick Start Script"
echo "=========================================="
echo ""

# Check if Python is installed
if ! command -v python3 &> /dev/null; then
    echo "❌ Python 3 is not installed. Please install Python 3.8 or higher."
    exit 1
fi

echo "✅ Python 3 found"
echo ""

# Check if pip is installed
if ! command -v pip3 &> /dev/null; then
    echo "❌ pip3 is not installed. Please install pip."
    exit 1
fi

echo "✅ pip3 found"
echo ""

# Install dependencies
echo "📦 Installing dependencies..."
pip3 install -r requirements.txt

if [ $? -eq 0 ]; then
    echo "✅ All dependencies installed successfully!"
    echo ""
else
    echo "❌ Error installing dependencies. Please check the error messages above."
    exit 1
fi

# Check if streamlit is installed
if ! command -v streamlit &> /dev/null; then
    echo "❌ Streamlit installation failed. Please try manual installation."
    exit 1
fi

echo "✅ Streamlit is ready"
echo ""

# Run the app
echo "🎉 Starting the Story Generator App..."
echo ""
echo "📱 The app will open in your browser at: http://localhost:8501"
echo "🌐 For mobile access on same WiFi: Find your IP and use http://YOUR_IP:8501"
echo ""
echo "⏹️  Press Ctrl+C to stop the server"
echo ""

streamlit run story_generator_enhanced.py
