#!/usr/bin/env python3
"""
Main application entry point for Hardware-Aware System Profiler & Bottleneck Analyzer
Professional CLI interface with comprehensive system profiling capabilities
"""

import argparse
import sys
import logging
import time
import signal
from pathlib import Path
from typing import Optional
import json

from rich.console import Console
from rich.panel import Panel
from rich.progress import Progress, SpinnerColumn, TextColumn
from rich.logging import RichHandler

# Import project modules
from config import *
from core.telemetry_collector import TelemetryCollector
from core.stress_tester import StressTester
from core.data_analyzer import DataAnalyzer
from core.report_generator import ReportGenerator
from ui.dashboard import create_dashboard

# Setup rich console
console = Console()

class SystemProfiler:
    """Main system profiler application"""
    
    def __init__(self):
        self.telemetry_collector = None
        self.stress_tester = None
        self.analyzer = None
        self.report_generator = None
        self.dashboard = None
        self.running = False
        
    def setup_logging(self, log_level: str = "INFO"):
        """Setup application logging"""
        logging.basicConfig(
            level=getattr(logging, log_level.upper()),
            format="%(message)s",
            datefmt="[%X]",
            handlers=[RichHandler(rich_tracebacks=True)]
        )
        self.logger = logging.getLogger(__name__)
        
    def initialize_components(self, config_override: Optional[dict] = None):
        """Initialize all system components"""
        config = config_override or TELEMETRY_CONFIG
        
        with Progress(
            SpinnerColumn(),
            TextColumn("[progress.description]{task.description}"),
            console=console
        ) as progress:
            
            # Initialize telemetry collector
            task = progress.add_task("Initializing telemetry collector...", total=None)
            self.telemetry_collector = TelemetryCollector(config)
            progress.update(task, description="Telemetry collector initialized")
            
            # Initialize stress tester
            task = progress.add_task("Initializing stress tester...", total=None)
            self.stress_tester = StressTester(STRESS_TEST_CONFIG)
            progress.update(task, description="Stress tester initialized")
            
            # Initialize data analyzer
            task = progress.add_task("Initializing data analyzer...", total=None)
            self.analyzer = DataAnalyzer(ANALYSIS_THRESHOLDS)
            progress.update(task, description="Data analyzer initialized")
            
            # Initialize report generator
            task = progress.add_task("Initializing report generator...", total=None)
            self.report_generator = ReportGenerator(REPORT_CONFIG)
            progress.update(task, description="Report generator initialized")
    
    def signal_handler(self, signum, frame):
        """Handle interrupt signals gracefully"""
        console.print("\n[yellow]Received interrupt signal. Shutting down gracefully...[/yellow]")
        self.stop_profiling()
        sys.exit(0)
    
    def start_profiling(self, duration: int = 60, sampling_rate: float = 1.0):
        """Start system profiling session"""
        self.running = True
        
        # Setup signal handlers
        signal.signal(signal.SIGINT, self.signal_handler)
        signal.signal(signal.SIGTERM, self.signal_handler)
        
        # Configure collector
        config = TELEMETRY_CONFIG.copy()
        config['sampling_rate'] = sampling_rate
        config['max_duration'] = duration
        
        self.telemetry_collector.config = config
        
        # Display startup banner
        console.clear()
        banner = Panel(
            "[bold blue]Hardware-Aware System Profiler & Bottleneck Analyzer[/bold]\n"
            "[dim]Professional system performance analysis tool[/dim]",
            border_style="blue",
            expand=False
        )
        console.print(banner)
        console.print()
        
        # Get system information
        system_info = self.telemetry_collector.get_system_info()
        self._display_system_info(system_info)
        
        # Start collection
        console.print("[green]Starting performance monitoring...[/green]")
        self.telemetry_collector.start_collection()
        
        # Monitor for specified duration
        start_time = time.time()
        with Progress() as progress:
            task = progress.add_task("Monitoring system performance...", total=duration)
            
            while self.running and (time.time() - start_time) < duration:
                elapsed = int(time.time() - start_time)
                progress.update(task, completed=elapsed)
                time.sleep(1)
        
        # Stop collection
        self.telemetry_collector.stop_collection()
        console.print("[green]Performance monitoring completed.[/green]")
    
    def run_stress_tests(self):
        """Run comprehensive stress test suite"""
        console.print("[cyan]Running comprehensive stress test suite...[/cyan]")
        
        with Progress() as progress:
            task = progress.add_task("Running stress tests...", total=None)
            results = self.stress_tester.run_comprehensive_test_suite()
            progress.update(task, description="Stress tests completed")
        
        # Display results
        self._display_stress_results(results)
        return results
    
    def analyze_performance(self):
        """Analyze collected performance data"""
        console.print("[cyan]Analyzing performance data...[/cyan]")
        
        # Get collected data
        telemetry_data = self.telemetry_collector.get_recent_data()
        
        if not telemetry_data:
            console.print("[red]No telemetry data available for analysis[/red]")
            return None
        
        # Perform analysis
        with Progress() as progress:
            task = progress.add_task("Analyzing performance metrics...", total=None)
            analysis = self.analyzer.analyze_telemetry_data(telemetry_data)
            progress.update(task, description="Analysis completed")
        
        # Display analysis
        self._display_analysis_results(analysis)
        return analysis
    
    def generate_reports(self, analysis_results: dict, stress_results: list):
        """Generate comprehensive reports"""
        console.print("[cyan]Generating performance reports...[/cyan]")
        
        system_info = self.telemetry_collector.get_system_info()
        telemetry_data = self.telemetry_collector.get_recent_data()
        
        with Progress() as progress:
            task = progress.add_task("Generating reports...", total=None)
            files = self.report_generator.generate_comprehensive_report(
                system_info=system_info,
                telemetry_data=telemetry_data,
                stress_test_results=stress_results,
                analysis_results=asdict(analysis_results) if hasattr(analysis_results, '__dict__') else analysis_results
            )
            progress.update(task, description="Reports generated")
        
        console.print("[green]Reports generated:[/green]")
        for file in files:
            console.print(f"  📄 {file}")
        
        return files
    
    def start_dashboard(self, dashboard_type: str = "terminal"):
        """Start interactive dashboard"""
        console.print(f"[cyan]Starting {dashboard_type} dashboard...[/cyan]")
        
        self.dashboard = create_dashboard(dashboard_type, VISUALIZATION_CONFIG)
        
        if dashboard_type == "web":
            console.print("Web dashboard available at: http://localhost:8050")
            self.dashboard.run_server(debug=False)
        else:
            # Terminal dashboard - continuous update
            self._run_terminal_dashboard()
    
    def _run_terminal_dashboard(self):
        """Run continuous terminal dashboard"""
        import threading
        
        def update_display():
            while self.running:
                try:
                    system_info = self.telemetry_collector.get_system_info()
                    telemetry_data = self.telemetry_collector.get_recent_data()
                    analysis = self.analyzer.analyze_telemetry_data(telemetry_data) if telemetry_data else None
                    
                    self.dashboard.display_system_overview(system_info)
                    self.dashboard.display_real_time_metrics(telemetry_data, analysis)
                    
                    time.sleep(2)  # Refresh every 2 seconds
                except Exception as e:
                    self.logger.error(f"Dashboard update error: {e}")
                    time.sleep(5)
        
        # Start dashboard update thread
        dashboard_thread = threading.Thread(target=update_display, daemon=True)
        dashboard_thread.start()
        
        # Keep main thread alive
        try:
            while self.running:
                time.sleep(1)
        except KeyboardInterrupt:
            self.stop_profiling()
    
    def stop_profiling(self):
        """Stop all profiling activities"""
        self.running = False
        if self.telemetry_collector and self.telemetry_collector.is_collecting:
            self.telemetry_collector.stop_collection()
        console.print("[yellow]Profiling stopped.[/yellow]")
    
    def _display_system_info(self, system_info: dict):
        """Display system information"""
        console.print("[bold]System Information:[/bold]")
        
        # CPU Info
        cpu = system_info.get('cpu', {})
        console.print(f"  [cyan]CPU:[/] {cpu.get('brand', 'Unknown')}")
        console.print(f"    Cores: {cpu.get('cores', 'N/A')} | Threads: {cpu.get('threads', 'N/A')}")
        
        # Memory Info
        memory = system_info.get('memory', {})
        console.print(f"  [cyan]Memory:[/] {memory.get('total_gb', 'N/A')} GB total")
        
        # GPU Info
        gpus = system_info.get('gpus', [])
        if gpus:
            console.print(f"  [cyan]GPU:[/] {len(gpus)} GPU(s) detected")
            for gpu in gpus:
                console.print(f"    {gpu.get('name', 'Unknown')} ({gpu.get('memory_total_mb', 'N/A')} MB)")
        else:
            console.print("  [cyan]GPU:[/] No dedicated GPU detected")
        
        console.print()
    
    def _display_stress_results(self, results: list):
        """Display stress test results"""
        console.print("[bold]Stress Test Results:[/bold]")
        
        for i, result in enumerate(results, 1):
            console.print(f"  [cyan]Test {i} ({result.workload_type.value}):[/]")
            console.print(f"    Duration: {result.duration_seconds:.2f}s")
            console.print(f"    CPU Utilization: {result.cpu_utilization:.1f}%")
            console.print(f"    Memory Utilization: {result.memory_utilization:.1f}%")
            console.print(f"    Performance Score: {result.performance_score:.1f}")
            if result.bottleneck_identified:
                console.print(f"    Bottleneck: {result.bottleneck_identified}")
            console.print()
    
    def _display_analysis_results(self, analysis):
        """Display analysis results"""
        console.print("[bold]Performance Analysis:[/bold]")
        
        # System bottlenecks
        bottlenecks = analysis.system_bottlenecks
        if bottlenecks:
            console.print("  [red]⚠️  System Bottlenecks:[/]")
            for bottleneck in bottlenecks:
                console.print(f"    • {bottleneck}")
        else:
            console.print("  [green]✅ No significant system bottlenecks detected[/]")
        
        console.print(f"  Performance Impact: [bold]{analysis.performance_impact:.1f}/100[/bold]")
        console.print(f"  Resource Allocation: [bold]{analysis.resource_allocation_score:.1f}/100[/bold]")
        
        # Recommendations
        if analysis.recommendations:
            console.print("  [cyan]Recommendations:[/]")
            for rec in analysis.recommendations:
                console.print(f"    • {rec}")
        
        console.print()

def main():
    """Main entry point"""
    parser = argparse.ArgumentParser(
        description="Hardware-Aware System Profiler & Bottleneck Analyzer",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  %(prog)s profile --duration 120          # Profile for 2 minutes
  %(prog)s stress-test                     # Run stress tests
  %(prog)s dashboard --type web           # Start web dashboard
  %(prog)s analyze --input data.json      # Analyze existing data
        """
    )
    
    parser.add_argument('--log-level', default='INFO', 
                       choices=['DEBUG', 'INFO', 'WARNING', 'ERROR'],
                       help='Set logging level')
    
    subparsers = parser.add_subparsers(dest='command', help='Available commands')
    
    # Profile command
    profile_parser = subparsers.add_parser('profile', help='Run system profiling')
    profile_parser.add_argument('--duration', type=int, default=60,
                              help='Profiling duration in seconds (default: 60)')
    profile_parser.add_argument('--sampling-rate', type=float, default=1.0,
                              help='Sampling rate in seconds (default: 1.0)')
    profile_parser.add_argument('--dashboard', action='store_true',
                              help='Start dashboard after profiling')
    
    # Stress test command
    stress_parser = subparsers.add_parser('stress-test', help='Run stress tests')
    stress_parser.add_argument('--iterations', type=int, default=3,
                             help='Number of test iterations (default: 3)')
    
    # Dashboard command
    dashboard_parser = subparsers.add_parser('dashboard', help='Start interactive dashboard')
    dashboard_parser.add_argument('--type', choices=['terminal', 'web'], 
                                default='terminal',
                                help='Dashboard type (default: terminal)')
    
    # Analyze command
    analyze_parser = subparsers.add_parser('analyze', help='Analyze existing data')
    analyze_parser.add_argument('--input', required=True,
                              help='Input data file (JSON format)')
    
    # Report command
    report_parser = subparsers.add_parser('report', help='Generate reports')
    report_parser.add_argument('--format', choices=['html', 'json', 'csv'],
                             default='html',
                             help='Report format (default: html)')
    
    args = parser.parse_args()
    
    if not args.command:
        parser.print_help()
        return
    
    # Initialize profiler
    profiler = SystemProfiler()
    profiler.setup_logging(args.log_level)
    
    try:
        if args.command == 'profile':
            profiler.initialize_components()
            profiler.start_profiling(args.duration, args.sampling_rate)
            
            # Run analysis
            analysis = profiler.analyze_performance()
            stress_results = profiler.run_stress_tests()
            
            # Generate reports
            profiler.generate_reports(analysis, stress_results)
            
            # Start dashboard if requested
            if args.dashboard:
                profiler.start_dashboard()
                
        elif args.command == 'stress-test':
            profiler.initialize_components()
            stress_results = profiler.run_stress_tests()
            
        elif args.command == 'dashboard':
            profiler.initialize_components()
            profiler.start_dashboard(args.type)
            
        elif args.command == 'analyze':
            # Load data and analyze
            with open(args.input, 'r') as f:
                data = json.load(f)
            # Implementation would depend on data format
            
        elif args.command == 'report':
            # Generate report from existing data
            pass
            
    except KeyboardInterrupt:
        console.print("\n[yellow]Operation cancelled by user[/yellow]")
    except Exception as e:
        console.print(f"[red]Error: {e}[/red]")
        if args.log_level == 'DEBUG':
            import traceback
            traceback.print_exc()
    finally:
        profiler.stop_profiling()

if __name__ == "__main__":
    main()