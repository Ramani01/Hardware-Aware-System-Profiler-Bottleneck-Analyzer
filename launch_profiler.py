#!/usr/bin/env python3
"""
Launcher script for Hardware-Aware System Profiler & Bottleneck Analyzer
Handles environment setup and launches the main application
"""

import subprocess
import sys
import os
from pathlib import Path

def install_requirements():
    """Install required packages"""
    print("Installing required packages...")
    try:
        subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"])
        print("Requirements installed successfully!")
        return True
    except subprocess.CalledProcessError as e:
        print(f"Failed to install requirements: {e}")
        return False

def check_python_version():
    """Check if Python version is compatible"""
    if sys.version_info < (3, 7):
        print("Python 3.7 or higher is required")
        return False
    return True

def main():
    """Main launcher function"""
    print("=" * 60)
    print("Hardware-Aware System Profiler & Bottleneck Analyzer")
    print("=" * 60)
    
    # Check Python version
    if not check_python_version():
        sys.exit(1)
    
    # Install requirements
    if not install_requirements():
        print("Please install requirements manually:")
        print("pip install -r requirements.txt")
        sys.exit(1)
    
    # Launch main application
    try:
        print("\nLaunching profiler...")
        subprocess.run([sys.executable, "main.py"] + sys.argv[1:])
    except KeyboardInterrupt:
        print("\nGoodbye!")
    except Exception as e:
        print(f"Error launching profiler: {e}")

if __name__ == "__main__":
    main()