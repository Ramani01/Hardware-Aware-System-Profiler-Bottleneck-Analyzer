#!/usr/bin/env python3
"""Quick test script to verify system profiler functionality"""

from core.telemetry_collector import TelemetryCollector
from config import TELEMETRY_CONFIG

def test_basic_functionality():
    """Test basic system information collection"""
    print("Testing Hardware-Aware System Profiler...")
    print("=" * 50)
    
    # Initialize collector
    tc = TelemetryCollector(TELEMETRY_CONFIG)
    
    # Get system information
    print("Collecting system information...")
    info = tc.get_system_info()
    
    print("\nSystem Information:")
    print("-" * 30)
    
    # Display CPU info
    cpu = info.get('cpu', {})
    print(f"CPU: {cpu.get('brand', 'Unknown')}")
    print(f"  Cores: {cpu.get('cores', 'N/A')}")
    print(f"  Threads: {cpu.get('threads', 'N/A')}")
    
    # Display Memory info
    memory = info.get('memory', {})
    print(f"Memory: {memory.get('total_gb', 'N/A')} GB total")
    print(f"  Available: {memory.get('available_gb', 'N/A')} GB")
    
    # Display GPU info
    gpus = info.get('gpus', [])
    print(f"GPUs: {len(gpus)} detected")
    for i, gpu in enumerate(gpus):
        print(f"  GPU {i+1}: {gpu.get('name', 'Unknown')}")
        print(f"    Memory: {gpu.get('memory_total_mb', 'N/A')} MB")
    
    # Test metrics collection
    print("\nTesting real-time metrics collection...")
    metrics = tc.collect_all_metrics()
    
    print(f"CPU Utilization: {metrics['cpu']['cpu_percent']:.1f}%")
    print(f"Memory Usage: {metrics['memory']['virtual_memory']['percent']:.1f}%")
    
    if metrics['gpu']['gpus']:
        gpu = metrics['gpu']['gpus'][0]
        print(f"GPU Utilization: {gpu['load_percent']:.1f}%")
        print(f"GPU Memory: {gpu['memory_percent']:.1f}%")
    
    print("\n✅ System profiler is working correctly!")

if __name__ == "__main__":
    test_basic_functionality()