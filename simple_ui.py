#!/usr/bin/env python3
"""
Simple, elegant UI for Hardware-Aware System Profiler
Vertical layout with professional design aesthetics
"""

import tkinter as tk
from tkinter import ttk, scrolledtext
import threading
import time
from datetime import datetime
import psutil
import json

from core.telemetry_collector import TelemetryCollector
from core.stress_tester import StressTester
from core.data_analyzer import DataAnalyzer
from config import TELEMETRY_CONFIG, STRESS_TEST_CONFIG, ANALYSIS_THRESHOLDS

class SimpleProfilerUI:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("Hardware-Aware System Profiler & Bottleneck Analyzer")
        self.root.geometry("800x700")
        self.root.configure(bg='#2E3440')  # Nord dark theme
        
        # Initialize components
        self.collector = TelemetryCollector(TELEMETRY_CONFIG)
        self.stress_tester = StressTester(STRESS_TEST_CONFIG)
        self.analyzer = DataAnalyzer(ANALYSIS_THRESHOLDS)
        
        self.is_monitoring = False
        self.monitoring_thread = None
        self.data_buffer = []
        
        self.setup_ui()
        
    def setup_ui(self):
        """Create the vertical UI layout"""
        # Main container
        main_frame = tk.Frame(self.root, bg='#2E3440')
        main_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)
        
        # Header
        self.create_header(main_frame)
        
        # System Info Section
        self.create_system_info_section(main_frame)
        
        # Real-time Metrics Section
        self.create_metrics_section(main_frame)
        
        # Controls Section
        self.create_controls_section(main_frame)
        
        # Analysis Results Section
        self.create_analysis_section(main_frame)
        
        # Status Bar
        self.create_status_bar(main_frame)
        
    def create_header(self, parent):
        """Create header with title and description"""
        header_frame = tk.Frame(parent, bg='#2E3440')
        header_frame.pack(fill=tk.X, pady=(0, 20))
        
        title_label = tk.Label(
            header_frame,
            text="Hardware-Aware System Profiler",
            font=('Segoe UI', 18, 'bold'),
            fg='#88C0D0',
            bg='#2E3440'
        )
        title_label.pack()
        
        subtitle_label = tk.Label(
            header_frame,
            text="Professional Performance Analysis & Bottleneck Detection",
            font=('Segoe UI', 10),
            fg='#ECEFF4',
            bg='#2E3440'
        )
        subtitle_label.pack()
        
    def create_system_info_section(self, parent):
        """Create system information display"""
        info_frame = tk.LabelFrame(
            parent,
            text="System Information",
            font=('Segoe UI', 11, 'bold'),
            fg='#88C0D0',
            bg='#3B4252',
            relief='flat'
        )
        info_frame.pack(fill=tk.X, pady=(0, 15))
        
        # Get system info
        system_info = self.collector.get_system_info()
        
        # CPU Info
        cpu_info = system_info.get('cpu', {})
        cpu_text = f"CPU: {cpu_info.get('brand', 'Unknown')}\n"
        cpu_text += f"Cores: {cpu_info.get('cores', 'N/A')} | Threads: {cpu_info.get('threads', 'N/A')}"
        
        cpu_label = tk.Label(
            info_frame,
            text=cpu_text,
            font=('Segoe UI', 9),
            fg='#ECEFF4',
            bg='#3B4252',
            justify=tk.LEFT
        )
        cpu_label.pack(anchor='w', padx=10, pady=5)
        
        # Memory Info
        memory_info = system_info.get('memory', {})
        mem_text = f"Memory: {memory_info.get('total_gb', 'N/A')} GB Total"
        
        mem_label = tk.Label(
            info_frame,
            text=mem_text,
            font=('Segoe UI', 9),
            fg='#ECEFF4',
            bg='#3B4252',
            justify=tk.LEFT
        )
        mem_label.pack(anchor='w', padx=10, pady=5)
        
        # GPU Info
        gpus = system_info.get('gpus', [])
        gpu_text = f"GPUs: {len(gpus)} detected"
        if gpus:
            gpu_text += f" - {gpus[0].get('name', 'Unknown')}"
        
        gpu_label = tk.Label(
            info_frame,
            text=gpu_text,
            font=('Segoe UI', 9),
            fg='#ECEFF4',
            bg='#3B4252',
            justify=tk.LEFT
        )
        gpu_label.pack(anchor='w', padx=10, pady=5)
        
    def create_metrics_section(self, parent):
        """Create real-time metrics display"""
        metrics_frame = tk.LabelFrame(
            parent,
            text="Real-time Performance Metrics",
            font=('Segoe UI', 11, 'bold'),
            fg='#88C0D0',
            bg='#3B4252',
            relief='flat'
        )
        metrics_frame.pack(fill=tk.X, pady=(0, 15))
        
        # Metrics display area
        self.metrics_text = tk.Text(
            metrics_frame,
            height=8,
            font=('Consolas', 9),
            bg='#2E3440',
            fg='#ECEFF4',
            relief='flat',
            state='disabled'
        )
        self.metrics_text.pack(fill=tk.BOTH, padx=10, pady=10)
        
        # Scrollbar for metrics
        metrics_scrollbar = ttk.Scrollbar(metrics_frame, command=self.metrics_text.yview)
        metrics_scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        self.metrics_text.config(yscrollcommand=metrics_scrollbar.set)
        
    def create_controls_section(self, parent):
        """Create control buttons"""
        controls_frame = tk.Frame(parent, bg='#2E3440')
        controls_frame.pack(fill=tk.X, pady=(0, 15))
        
        # Start/Stop monitoring button
        self.monitor_btn = tk.Button(
            controls_frame,
            text="Start Monitoring",
            command=self.toggle_monitoring,
            font=('Segoe UI', 10, 'bold'),
            bg='#434C5E',
            fg='#ECEFF4',
            activebackground='#4C566A',
            activeforeground='#ECEFF4',
            relief='flat',
            padx=20,
            pady=8
        )
        self.monitor_btn.pack(side=tk.LEFT, padx=(0, 10))
        
        # Run stress test button
        stress_btn = tk.Button(
            controls_frame,
            text="Run Stress Test",
            command=self.run_stress_test,
            font=('Segoe UI', 10),
            bg='#434C5E',
            fg='#ECEFF4',
            activebackground='#4C566A',
            activeforeground='#ECEFF4',
            relief='flat',
            padx=20,
            pady=8
        )
        stress_btn.pack(side=tk.LEFT, padx=(0, 10))
        
        # Analyze button
        analyze_btn = tk.Button(
            controls_frame,
            text="Analyze Performance",
            command=self.run_analysis,
            font=('Segoe UI', 10),
            bg='#434C5E',
            fg='#ECEFF4',
            activebackground='#4C566A',
            activeforeground='#ECEFF4',
            relief='flat',
            padx=20,
            pady=8
        )
        analyze_btn.pack(side=tk.LEFT)
        
    def create_analysis_section(self, parent):
        """Create analysis results display"""
        analysis_frame = tk.LabelFrame(
            parent,
            text="Performance Analysis",
            font=('Segoe UI', 11, 'bold'),
            fg='#88C0D0',
            bg='#3B4252',
            relief='flat'
        )
        analysis_frame.pack(fill=tk.BOTH, expand=True, pady=(0, 15))
        
        # Analysis results area
        self.analysis_text = scrolledtext.ScrolledText(
            analysis_frame,
            height=10,
            font=('Segoe UI', 9),
            bg='#2E3440',
            fg='#ECEFF4',
            relief='flat',
            wrap=tk.WORD
        )
        self.analysis_text.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
    def create_status_bar(self, parent):
        """Create status bar"""
        status_frame = tk.Frame(parent, bg='#2E3440')
        status_frame.pack(fill=tk.X)
        
        self.status_label = tk.Label(
            status_frame,
            text="Ready",
            font=('Segoe UI', 9),
            fg='#88C0D0',
            bg='#2E3440'
        )
        self.status_label.pack(side=tk.LEFT)
        
        # Timestamp
        self.time_label = tk.Label(
            status_frame,
            text="",
            font=('Segoe UI', 9),
            fg='#ECEFF4',
            bg='#2E3440'
        )
        self.time_label.pack(side=tk.RIGHT)
        
    def toggle_monitoring(self):
        """Toggle real-time monitoring"""
        if not self.is_monitoring:
            self.start_monitoring()
        else:
            self.stop_monitoring()
            
    def start_monitoring(self):
        """Start real-time monitoring"""
        self.is_monitoring = True
        self.monitor_btn.config(text="Stop Monitoring", bg='#BF616A')
        self.status_label.config(text="Monitoring active...")
        
        # Clear previous data
        self.data_buffer = []
        self.metrics_text.config(state='normal')
        self.metrics_text.delete(1.0, tk.END)
        self.metrics_text.config(state='disabled')
        
        # Start monitoring thread
        self.monitoring_thread = threading.Thread(target=self.monitoring_loop, daemon=True)
        self.monitoring_thread.start()
        
    def stop_monitoring(self):
        """Stop real-time monitoring"""
        self.is_monitoring = False
        self.monitor_btn.config(text="Start Monitoring", bg='#434C5E')
        self.status_label.config(text="Monitoring stopped")
        
    def monitoring_loop(self):
        """Background monitoring loop"""
        while self.is_monitoring:
            try:
                # Collect metrics
                metrics = self.collector.collect_all_metrics()
                self.data_buffer.append(metrics)
                
                # Keep only last 50 samples
                if len(self.data_buffer) > 50:
                    self.data_buffer.pop(0)
                
                # Update UI
                self.root.after(0, self.update_metrics_display, metrics)
                
                # Update timestamp
                current_time = datetime.now().strftime("%H:%M:%S")
                self.root.after(0, lambda: self.time_label.config(text=current_time))
                
                time.sleep(1)  # Update every second
                
            except Exception as e:
                self.root.after(0, lambda e=e: self.status_label.config(text=f"Error: {str(e)}"))
                break
                
    def update_metrics_display(self, metrics):
        """Update metrics display"""
        self.metrics_text.config(state='normal')
        
        # Format metrics for display
        cpu_percent = metrics['cpu']['cpu_percent']
        memory_percent = metrics['memory']['virtual_memory']['percent']
        
        # Color coding based on utilization
        cpu_color = self.get_utilization_color(cpu_percent)
        mem_color = self.get_utilization_color(memory_percent)
        
        # Create formatted display
        timestamp = datetime.fromtimestamp(metrics['timestamp']).strftime("%H:%M:%S")
        display_text = f"[{timestamp}] "
        display_text += f"CPU: {cpu_percent:5.1f}% "
        display_text += f"Memory: {memory_percent:5.1f}%"
        
        # Add GPU info if available
        if metrics['gpu']['gpus']:
            gpu_load = metrics['gpu']['gpus'][0]['load_percent']
            gpu_color = self.get_utilization_color(gpu_load)
            display_text += f" GPU: {gpu_load:5.1f}%"
        
        # Add temperature if available
        if 'thermal' in metrics and metrics['thermal'].get('cpu_temperature', {}).get('current'):
            temp = metrics['thermal']['cpu_temperature']['current']
            temp_color = '#BF616A' if temp > 80 else '#A3BE8C'
            display_text += f" Temp: {temp:5.1f}°C"
        
        display_text += "\n"
        
        # Insert at beginning
        self.metrics_text.insert(1.0, display_text)
        
        # Limit display to 20 lines
        lines = self.metrics_text.get(1.0, tk.END).split('\n')
        if len(lines) > 21:  # 20 lines + empty line
            self.metrics_text.delete(f"{len(lines)-1}.0", tk.END)
            
        self.metrics_text.config(state='disabled')
        
    def get_utilization_color(self, value):
        """Get color based on utilization percentage"""
        if value < 60:
            return '#A3BE8C'  # Green
        elif value < 80:
            return '#EBCB8B'  # Yellow
        else:
            return '#BF616A'  # Red
            
    def run_stress_test(self):
        """Run stress test in background thread"""
        self.status_label.config(text="Running stress test...")
        
        def stress_worker():
            try:
                results = self.stress_tester.run_comprehensive_test_suite()
                self.root.after(0, lambda: self.display_stress_results(results))
            except Exception as e:
                self.root.after(0, lambda: self.status_label.config(text=f"Stress test error: {str(e)}"))
                
        threading.Thread(target=stress_worker, daemon=True).start()
        
    def display_stress_results(self, results):
        """Display stress test results"""
        self.analysis_text.delete(1.0, tk.END)
        self.analysis_text.insert(tk.END, "=== Stress Test Results ===\n\n")
        
        for i, result in enumerate(results, 1):
            self.analysis_text.insert(tk.END, f"Test {i} ({result.workload_type.value}):\n")
            self.analysis_text.insert(tk.END, f"  Duration: {result.duration_seconds:.2f}s\n")
            self.analysis_text.insert(tk.END, f"  CPU Utilization: {result.cpu_utilization:.1f}%\n")
            self.analysis_text.insert(tk.END, f"  Memory Utilization: {result.memory_utilization:.1f}%\n")
            self.analysis_text.insert(tk.END, f"  Performance Score: {result.performance_score:.1f}\n")
            if result.bottleneck_identified:
                self.analysis_text.insert(tk.END, f"  Bottleneck: {result.bottleneck_identified}\n")
            self.analysis_text.insert(tk.END, "\n")
            
        self.status_label.config(text="Stress test completed")
        
    def run_analysis(self):
        """Run performance analysis"""
        if not self.data_buffer:
            self.status_label.config(text="No data to analyze - start monitoring first")
            return
            
        self.status_label.config(text="Analyzing performance data...")
        
        def analysis_worker():
            try:
                analysis = self.analyzer.analyze_telemetry_data(self.data_buffer)
                self.root.after(0, lambda: self.display_analysis_results(analysis))
            except Exception as e:
                self.root.after(0, lambda: self.status_label.config(text=f"Analysis error: {str(e)}"))
                
        threading.Thread(target=analysis_worker, daemon=True).start()
        
    def display_analysis_results(self, analysis):
        """Display analysis results"""
        self.analysis_text.delete(1.0, tk.END)
        self.analysis_text.insert(tk.END, "=== Performance Analysis ===\n\n")
        
        # System bottlenecks
        bottlenecks = analysis.system_bottlenecks
        if bottlenecks:
            self.analysis_text.insert(tk.END, "⚠️  System Bottlenecks:\n")
            for bottleneck in bottlenecks:
                self.analysis_text.insert(tk.END, f"  • {bottleneck}\n")
        else:
            self.analysis_text.insert(tk.END, "✅ No significant bottlenecks detected\n")
            
        self.analysis_text.insert(tk.END, f"\nPerformance Impact: {analysis.performance_impact:.1f}/100\n")
        self.analysis_text.insert(tk.END, f"Resource Allocation: {analysis.resource_allocation_score:.1f}/100\n\n")
        
        # Recommendations
        if analysis.recommendations:
            self.analysis_text.insert(tk.END, "💡 Recommendations:\n")
            for rec in analysis.recommendations:
                self.analysis_text.insert(tk.END, f"  • {rec}\n")
                
        self.status_label.config(text="Analysis completed")
        
    def run(self):
        """Start the UI"""
        self.root.mainloop()

def main():
    """Main entry point"""
    app = SimpleProfilerUI()
    app.run()

if __name__ == "__main__":
    main()