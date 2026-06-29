#!/bin/bash

# Python Practice Platform - Installation Script
# This script sets up the Python Practice Platform for college students

echo "🐍 Python Practice Platform - Installation Script"
echo "=================================================="

# Check if Python is installed
if ! command -v python3 &> /dev/null; then
    echo "❌ Python 3 is not installed. Please install Python 3.7 or higher."
    exit 1
fi

# Check Python version
python_version=$(python3 -c 'import sys; print(".".join(map(str, sys.version_info[:2])))')
echo "✅ Python version: $python_version"

# Check if pip is installed
if ! command -v pip3 &> /dev/null; then
    echo "❌ pip3 is not installed. Please install pip."
    exit 1
fi

echo "✅ pip3 is available"

# Install dependencies
echo "📦 Installing dependencies..."
pip3 install -r requirements.txt

if [ $? -eq 0 ]; then
    echo "✅ Dependencies installed successfully"
else
    echo "❌ Failed to install dependencies"
    exit 1
fi

# Make run.py executable
chmod +x run.py

echo ""
echo "🎉 Installation completed successfully!"
echo ""
echo "To start the application:"
echo "  python3 run.py"
echo ""
echo "Or simply run:"
echo "  ./run.py"
echo ""
echo "The application will be available at: http://localhost:5000"
echo ""
echo "Happy coding! 🚀"
