# Hardware-Aware System Profiler & Bottleneck Analyzer

A professional-grade Python telemetry tool that monitors real-time CPU/GPU performance metrics, runs automated stress tests to differentiate compute-bound vs memory-bound workloads, and provides data-driven insights for hardware resource allocation - similar to AMD μProf.

## 🚀 Features

### Real-time Performance Monitoring
- **CPU Metrics**: Core frequency, utilization, context switching, load averages
- **GPU Metrics**: Utilization, memory usage, temperature, power draw
- **Memory Metrics**: Virtual/swap memory usage, available memory
- **Thermal Metrics**: CPU/GPU temperatures, thermal throttling detection
- **System Information**: Comprehensive hardware specifications

### Automated Stress Testing
- **Compute-Bound Tests**: CPU-intensive prime number calculations
- **Memory-Bound Tests**: Large dataset manipulation with configurable access patterns
- **Workload Differentiation**: Automatic classification of workload types
- **Performance Scoring**: Quantitative performance assessment

### Advanced Analysis Engine
- **Bottleneck Detection**: Identifies CPU, memory, GPU, and thermal bottlenecks
- **Resource Allocation Analysis**: Efficiency scoring and optimization recommendations
- **Trend Analysis**: Performance pattern recognition and anomaly detection
- **Severity Classification**: Priority-based issue categorization

### Professional Visualization
- **Terminal Dashboard**: Sophisticated CLI interface with vertical layout
- **Simple GUI**: Elegant Tkinter-based interface with dark theme
- **Web Dashboard**: Interactive web-based monitoring (Dash/Plotly)
- **Real-time Updates**: Continuous metric display with color-coded status indicators
- **ASCII Charts**: Terminal-based trend visualization

### Comprehensive Reporting
- **Multi-format Reports**: HTML, JSON, and CSV output formats
- **Executive Summaries**: High-level performance overviews
- **Detailed Insights**: Component-specific recommendations
- **Technical Documentation**: In-depth analysis methodology

## 📋 System Requirements

- **Python**: 3.7 or higher
- **Operating System**: Windows, Linux, or macOS
- **RAM**: Minimum 4GB (8GB+ recommended)
- **Storage**: 500MB free space for logs and reports

## 🛠️ Installation

1. **Clone or download the project**
```bash
cd "Hardware-Aware System Profiler & Bottleneck Analyzer"
```

2. **Install dependencies**
```bash
python launch_profiler.py
```

Or manually install:
```bash
pip install -r requirements.txt
```

## 🎯 Quick Start

### Basic System Profiling
```bash
# Profile system for 60 seconds
python main.py profile

# Profile for 2 minutes with custom sampling
python main.py profile --duration 120 --sampling-rate 0.5
```

### Simple Graphical UI
```bash
# Launch the simple, elegant GUI
python launch_ui.py

# Or directly run the UI
python simple_ui.py
```

### Run Stress Tests
```bash
# Execute comprehensive stress test suite
python main.py stress-test

# Run with custom iterations
python main.py stress-test --iterations 5
```

### Interactive Dashboard
```bash
# Terminal-based dashboard
python main.py dashboard

# Web-based dashboard
python main.py dashboard --type web
```

### Generate Reports
```bash
# Generate HTML report after profiling
python main.py profile --duration 30
```

## 🔧 Command Reference

### Profile Command
```
python main.py profile [OPTIONS]

Options:
  --duration SECONDS     Profiling duration (default: 60)
  --sampling-rate SEC    Sampling interval (default: 1.0)
  --dashboard           Start dashboard after profiling
```

### Stress Test Command
```
python main.py stress-test [OPTIONS]

Options:
  --iterations COUNT    Number of test iterations (default: 3)
```

### Dashboard Command
```
python main.py dashboard [OPTIONS]

Options:
  --type TYPE          Dashboard type: terminal|web (default: terminal)
```

### Analysis Command
```
python main.py analyze --input DATA_FILE.json
```

## 📊 Key Metrics Monitored

### CPU Performance
- Utilization percentage (overall and per-core)
- Current/core frequency (MHz)
- Context switches per second
- CPU load averages
- Time spent in user/system/idle states

### Memory Performance
- Virtual memory usage percentage
- Available memory (GB)
- Swap memory utilization
- Memory allocation patterns

### GPU Performance
- GPU utilization percentage
- Video memory usage
- Temperature monitoring
- Power consumption
- Fan speed (when available)

### Thermal Management
- CPU temperature (°C)
- GPU temperature (°C)
- Thermal throttling detection
- Cooling system efficiency

## 🎨 Visualization Features

### Terminal Dashboard
- Vertical layout design (user preference)
- Color-coded status indicators
- Real-time metric updates
- ASCII chart visualization
- Professional panel-based interface

### Web Dashboard
- Responsive design
- Interactive charts and graphs
- Real-time data streaming
- Customizable views
- Export capabilities

## 📈 Analysis Capabilities

### Bottleneck Identification
- **CPU Bottlenecks**: >85% utilization thresholds
- **Memory Bottlenecks**: >80% usage detection
- **GPU Bottlenecks**: High utilization with low memory
- **Thermal Issues**: Temperature-based throttling
- **Context Switching**: Excessive OS overhead

### Workload Classification
- **Compute-Bound**: CPU-intensive algorithmic workloads
- **Memory-Bound**: Data movement and memory access patterns
- **Mixed Workloads**: Balanced resource utilization
- **I/O Bound**: Storage and network limitations

### Resource Optimization
- Efficiency scoring (0-100 scale)
- Optimal utilization ranges
- Upgrade recommendations
- Configuration suggestions

## 📁 Project Structure

```
Hardware-Aware System Profiler & Bottleneck Analyzer/
├── config.py                 # Global configuration settings
├── main.py                  # Main application entry point
├── launch_profiler.py       # Installation and launch script
├── test_system.py          # System verification script
├── requirements.txt        # Python dependencies
├── core/                   # Core functionality modules
│   ├── __init__.py
│   ├── telemetry_collector.py    # Real-time metrics collection
│   ├── stress_tester.py         # Automated stress testing
│   ├── data_analyzer.py         # Performance analysis engine
│   └── report_generator.py      # Report generation system
├── ui/                     # User interface components
│   ├── __init__.py
│   └── dashboard.py             # Terminal and web dashboards
├── data/                   # Data storage directory
├── logs/                   # Log files
├── reports/                # Generated reports
└── temp/                   # Temporary files
```

## ⚙️ Configuration

The system can be customized through `config.py`:

### Telemetry Settings
```python
TELEMETRY_CONFIG = {
    "sampling_rate": 1.0,        # Collection interval (seconds)
    "max_duration": 3600,        # Maximum profiling time
    "buffer_size": 1000,         # Data buffer capacity
}
```

### Analysis Thresholds
```python
ANALYSIS_THRESHOLDS = {
    "cpu_bottleneck_threshold": 85.0,     # CPU utilization %
    "memory_bottleneck_threshold": 80.0,  # Memory usage %
    "thermal_throttle_threshold": 90.0,   # Temperature °C
}
```

### Visualization Options
```python
VISUALIZATION_CONFIG = {
    "theme": "dark",              # Color theme
    "layout": "vertical",         # Display layout
    "refresh_rate": 1000,         # Update frequency (ms)
}
```

## 📤 Output Formats

### HTML Reports
Professional web-based reports with:
- Executive summaries
- Interactive charts
- Detailed recommendations
- Technical specifications

### JSON Reports
Structured data for:
- Programmatic analysis
- Integration with other tools
- Custom reporting
- Data archiving

### CSV Reports
Spreadsheet-compatible format for:
- Quick data review
- Import into analytics tools
- Sharing with stakeholders

## 🔒 Privacy & Security

- **Local Processing**: All data processed on your machine
- **No External Dependencies**: Works offline after initial setup
- **Data Control**: Full ownership of collected metrics
- **Secure Storage**: Reports saved locally with timestamps

## 🤝 Contributing

Contributions welcome! Areas for improvement:
- Additional GPU vendor support
- Enhanced thermal monitoring
- Machine learning-based predictions
- Cloud integration capabilities
- Mobile dashboard applications

## 📄 License

This project is provided as-is for educational and professional use. Please respect hardware manufacturer guidelines when conducting performance testing.

## 🆘 Troubleshooting

### Common Issues

**Import Errors**: Ensure all dependencies are installed
```bash
pip install -r requirements.txt --upgrade
```

**Permission Denied**: Run with appropriate privileges
```bash
# Linux/macOS
sudo python main.py profile

# Windows (Run as Administrator)
```

**GPU Detection**: Install appropriate drivers and libraries
```bash
# NVIDIA systems
pip install nvidia-ml-py3
```

**Memory Issues**: Reduce sampling rate or buffer size in config.py

## 📞 Support

For issues, questions, or feature requests, please:
1. Check the troubleshooting section above
2. Review existing configuration options
3. Test with minimal profiling duration
4. Verify system meets minimum requirements

---

*Built with Python, psutil, Plotly/Dash, and Rich for professional system performance analysis*