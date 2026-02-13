#!/usr/bin/env python3
"""
Demo script showcasing the simple UI capabilities
"""

import time
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

print("🎨 Hardware Profiler UI Demo")
print("=" * 40)
print("Features demonstrated:")
print("• Vertical layout design")
print("• Real-time system monitoring")
print("• Professional dark theme")
print("• Color-coded metrics")
print("• Integrated stress testing")
print("• Performance analysis")
print()

print("🚀 Starting the Simple UI...")
print("Close the UI window to return to this demo.")

# Give user time to read
time.sleep(2)

# Launch the UI
try:
    import simple_ui
    app = simple_ui.SimpleProfilerUI()
    app.run()
except Exception as e:
    print(f"Error launching UI: {e}")
    print("Make sure all dependencies are installed:")
    print("pip install -r requirements.txt")

print("\n👋 Demo completed!")