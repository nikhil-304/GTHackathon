import sys
from datetime import datetime
from typing import Optional


class Logger:
    """Structured logger for consistent formatting across the application."""
    
    # Color codes for terminal output
    COLORS = {
        'HEADER': '\033[95m',
        'BLUE': '\033[94m',
        'CYAN': '\033[96m',
        'GREEN': '\033[92m',
        'YELLOW': '\033[93m',
        'RED': '\033[91m',
        'RESET': '\033[0m',
        'BOLD': '\033[1m',
    }
    
    # Log level icons
    ICONS = {
        'header': '═',
        'success': '✅',
        'error': '❌',
        'warning': '⚠️',
        'info': 'ℹ️',
        'step': '🚀',
        'chart': '📈',
        'csv': '📁',
        'pdf': '📄',
        'download': '📥',
        'data': '📊',
        'ai': '🤖',
        'wait': '⏳',
        'party': '🎉',
    }

    def __init__(self, module_name: str = "SERVER"):
        self.module_name = module_name

    def _print(self, message: str, level: str = "INFO"):
        """Print message with timestamp and flush to ensure immediate output."""
        timestamp = datetime.now().strftime("%H:%M:%S")
        print(f"[{timestamp}] [{self.module_name}] {message}", flush=True)

    def header(self, title: str):
        """Print a prominent header."""
        separator = "=" * 70
        self._print(f"\n{separator}")
        self._print(f"  {title}")
        self._print(f"{separator}\n")

    def step(self, step_num: int, total_steps: int, message: str):
        """Log a step in a multi-step process."""
        self._print(f"🚀 STEP {step_num}/{total_steps}: {message}")

    def success(self, message: str):
        """Log a successful operation."""
        self._print(f"✅ {message}")

    def error(self, message: str):
        """Log an error."""
        self._print(f"❌ ERROR: {message}")

    def warning(self, message: str):
        """Log a warning."""
        self._print(f"⚠️  WARNING: {message}")

    def info(self, message: str):
        """Log informational message."""
        self._print(f"ℹ️  {message}")

    def section(self, title: str):
        """Print a section separator."""
        self._print(f"\n{'─' * 70}")
        self._print(f"  {title}")
        self._print(f"{'─' * 70}\n")

    def data(self, label: str, value):
        """Log a data point."""
        if isinstance(value, (int, float)):
            self._print(f"   📊 {label}: {value:,}")
        else:
            self._print(f"   📊 {label}: {value}")

    def analysis(self, title: str, details: list):
        """Log analysis results."""
        self._print(f"   🔍 {title}:")
        for detail in details:
            self._print(f"      • {detail}")

    def upload_event(self, filename: str, file_id: str):
        """Log file upload event."""
        self._print(f"📁 FILE UPLOADED: {filename} (ID: {file_id})")

    def processing_event(self, stage: str, status: str):
        """Log processing stage."""
        icon = "⏳" if status == "processing" else "✅"
        self._print(f"{icon} {stage.upper()}: {status}")

    def chart_generated(self, chart_name: str, file_path: str):
        """Log chart generation."""
        self._print(f"   📈 {chart_name} → {file_path}")

    def pdf_generated(self, filename: str, file_size_kb: float):
        """Log PDF generation."""
        self._print(f"📄 PDF GENERATED: {filename} ({file_size_kb:.2f} KB)")

    def api_fallback(self, reason: str):
        """Log fallback to non-AI mode."""
        self._print(f"⚠️  FALLBACK: {reason}")
        self._print(f"   Using data-driven insights instead")

    def download_request(self, filename: str, client_ip: Optional[str] = None):
        """Log download request."""
        ip_info = f" from {client_ip}" if client_ip else ""
        self._print(f"📥 DOWNLOAD REQUESTED: {filename}{ip_info}")

    def exception(self, error_type: str, message: str, traceback_info: str = ""):
        """Log exception details."""
        self._print(f"❌ EXCEPTION [{error_type}]: {message}")
        if traceback_info:
            self._print(f"   Traceback: {traceback_info}")


# Global logger instance
logger = Logger("GTruth-API")
