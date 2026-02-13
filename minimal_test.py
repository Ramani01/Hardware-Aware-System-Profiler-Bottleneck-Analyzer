#!/usr/bin/env python3
"""Minimal test to verify core functionality"""

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from core.telemetry_collector import TelemetryCollector
from config import TELEMETRY_CONFIG

def minimal_test():
    print("=== Hardware Profiler Minimal Test ===")
    
    try:
        # Test 1: Initialize collector
        print("1. Initializing telemetry collector...")
        collector = TelemetryCollector(TELEMETRY_CONFIG)
        print("   ✓ Collector initialized")
        
        # Test 2: Get system info
        print("2. Collecting system information...")
        info = collector.get_system_info()
        print(f"   ✓ CPU: {info['cpu'].get('cores', 'N/A')} cores")
        print(f"   ✓ Memory: {info['memory'].get('total_gb', 'N/A')} GB")
        print(f"   ✓ GPUs: {len(info['gpus'])} detected")
        
        # Test 3: Collect metrics
        print("3. Collecting real-time metrics...")
        metrics = collector.collect_all_metrics()
        print(f"   ✓ CPU Utilization: {metrics['cpu']['cpu_percent']:.1f}%")
        print(f"   ✓ Memory Usage: {metrics['memory']['virtual_memory']['percent']:.1f}%")
        
        if metrics['gpu']['gpus']:
            gpu = metrics['gpu']['gpus'][0]
            print(f"   ✓ GPU Utilization: {gpu['load_percent']:.1f}%")
        
        print("\n🎉 All core functionality working correctly!")
        return True
        
    except Exception as e:
        print(f"\n❌ Error: {e}")
        import traceback
        traceback.print_exc()
        return False

if __name__ == "__main__":
    success = minimal_test()
    sys.exit(0 if success else 1)