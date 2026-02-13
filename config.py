"""
Configuration module for Hardware-Aware System Profiler & Bottleneck Analyzer
"""

import os
from pathlib import Path

# Project configuration
PROJECT_NAME = "Hardware-Aware System Profiler & Bottleneck Analyzer"
VERSION = "1.0.0"
AUTHOR = "System Performance Team"

# Directory paths
BASE_DIR = Path(__file__).parent.absolute()
DATA_DIR = BASE_DIR / "data"
LOGS_DIR = BASE_DIR / "logs"
REPORTS_DIR = BASE_DIR / "reports"
TEMP_DIR = BASE_DIR / "temp"

# Create directories if they don't exist
for directory in [DATA_DIR, LOGS_DIR, REPORTS_DIR, TEMP_DIR]:
    directory.mkdir(exist_ok=True)

# Telemetry configuration
TELEMETRY_CONFIG = {
    "sampling_rate": 1.0,  # seconds
    "max_duration": 3600,  # seconds (1 hour)
    "buffer_size": 1000,
    "cpu_metrics": [
        "cpu_percent",
        "cpu_freq",
        "cpu_count",
        "cpu_times",
        "load_avg"
    ],
    "gpu_metrics": [
        "gpu_utilization",
        "gpu_memory_used",
        "gpu_memory_total",
        "gpu_temperature",
        "gpu_power_draw"
    ],
    "memory_metrics": [
        "virtual_memory",
        "swap_memory",
        "memory_percent"
    ],
    "thermal_metrics": [
        "cpu_temp",
        "gpu_temp",
        "package_temp"
    ]
}

# Stress test configuration
STRESS_TEST_CONFIG = {
    "compute_bound": {
        "duration": 30,  # seconds
        "threads": "auto",  # or specific number
        "intensity": "high"
    },
    "memory_bound": {
        "duration": 30,  # seconds
        "memory_size": "50%",  # percentage of available RAM
        "access_pattern": "sequential"
    },
    "iterations": 3,
    "cooldown_period": 5  # seconds between tests
}

# Analysis thresholds
ANALYSIS_THRESHOLDS = {
    "cpu_bottleneck_threshold": 85.0,  # percentage
    "memory_bottleneck_threshold": 80.0,  # percentage
    "gpu_bottleneck_threshold": 85.0,  # percentage
    "thermal_throttle_threshold": 90.0,  # Celsius
    "context_switch_threshold": 10000  # switches per second
}

# Visualization settings
VISUALIZATION_CONFIG = {
    "theme": "dark",
    "primary_color": "#2E86AB",
    "secondary_color": "#A23B72",
    "accent_color": "#F18F01",
    "warning_color": "#C73E1D",
    "success_color": "#4CAF50",
    "layout": "vertical",  # vertical or grid
    "refresh_rate": 1000  # milliseconds
}

# Logging configuration
LOGGING_CONFIG = {
    "level": "INFO",
    "format": "%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    "file": str(LOGS_DIR / "profiler.log"),
    "max_bytes": 10485760,  # 10MB
    "backup_count": 5
}

# Report settings
REPORT_CONFIG = {
    "formats": ["html", "json", "csv"],
    "include_charts": True,
    "include_recommendations": True,
    "timestamp_format": "%Y-%m-%d_%H-%M-%S"
}