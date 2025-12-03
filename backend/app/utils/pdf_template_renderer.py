from jinja2 import Environment, FileSystemLoader
from weasyprint import HTML
from pathlib import Path
from typing import Dict, Any, List
from datetime import datetime
from .file_utils import TEMPLATES_DIR


def number_format(value):
    if isinstance(value, (int, float)):
        return "{:,}".format(value)
    return value


def render_pdf(
    kpis: Dict[str, Any],
    insights: Dict[str, Any],
    chart_paths: List[str],
    output_path: Path
):
    """
    Renders the HTML template and converts it to PDF.
    """
    env = Environment(loader=FileSystemLoader(str(TEMPLATES_DIR)))
    env.filters['number_format'] = number_format
    template = env.get_template('report_template.html')

    # Prepare context
    context = {
        "kpis": kpis,
        "insights": insights,
        "chart_paths": chart_paths,
        "generated_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    }

    html_content = template.render(context)

    # Generate PDF
    HTML(
        string=html_content,
        base_url=str(TEMPLATES_DIR)
    ).write_pdf(str(output_path))
    return str(output_path)
