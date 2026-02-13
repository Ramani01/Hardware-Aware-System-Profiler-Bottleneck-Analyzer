#!/usr/bin/env python3
"""
Launcher for the Simple UI version of Hardware-Aware System Profiler
"""

import subprocess
import sys
import os

def main():
    """Launch the simple UI"""
    print("🚀 Launching Hardware Profiler Simple UI...")
    print("Hardware-Aware System Profiler & Bottleneck Analyzer")
    print("=" * 50)
    
    try:
        # Launch the UI
        subprocess.run([sys.executable, "simple_ui.py"])
    except KeyboardInterrupt:
        print("\n👋 Goodbye!")
    except Exception as e:
        print(f"❌ Error launching UI: {e}")
        print("Try running: python simple_ui.py")

if __name__ == "__main__":
    main()