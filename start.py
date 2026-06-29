#!/usr/bin/env python3
"""
Python Practice Platform - Quick Start Script
This script starts the Flask application on port 8000
"""

import subprocess
import sys
import webbrowser
import time

def main():
    print("🐍 Python Practice Platform - Quick Start")
    print("=" * 50)
    print("🚀 Starting the application...")
    print("📍 The application will be available at: http://localhost:8000")
    print("⏹️  Press Ctrl+C to stop the server")
    print("=" * 50)
    
    try:
        # Start the Flask application
        subprocess.run([sys.executable, "app_simple.py"])
    except KeyboardInterrupt:
        print("\n👋 Server stopped. Goodbye!")
    except Exception as e:
        print(f"❌ Error: {e}")
        print("\nTrying to open browser anyway...")
        webbrowser.open("http://localhost:8000")

if __name__ == "__main__":
    main()
