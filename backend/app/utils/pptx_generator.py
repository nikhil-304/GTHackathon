from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN
from pathlib import Path
from typing import Dict, Any, List
from datetime import datetime


def generate_pptx(
    kpis: Dict[str, Any],
    insights: Dict[str, Any],
    chart_paths: List[str],
    output_path: Path,
):
    """
    Generates a GroundTruth AI branded PowerPoint presentation.
    """
    prs = Presentation()
    prs.slide_width = Inches(10)
    prs.slide_height = Inches(7.5)

    # GroundTruth AI Brand Colors
    GT_BLUE = RGBColor(0x00, 0x4E, 0x89)  # #004E89
    GT_ORANGE = RGBColor(0xFF, 0x6B, 0x35)  # #FF6B35
    GT_DARK_GRAY = RGBColor(0x1F, 0x29, 0x37)
    GT_LIGHT_GRAY = RGBColor(0x64, 0x74, 0x8B)

    # Slide 1: Title Slide
    title_slide_layout = prs.slide_layouts[6]  # Blank layout
    slide = prs.slides.add_slide(title_slide_layout)

    # Add blue background
    background = slide.shapes.add_shape(
        1, 0, 0, prs.slide_width, prs.slide_height  # Rectangle
    )
    background.fill.solid()
    background.fill.fore_color.rgb = GT_BLUE
    background.line.fill.background()

    # Add orange accent bar
    accent = slide.shapes.add_shape(1, 0, Inches(6.8), prs.slide_width, Inches(0.7))
    accent.fill.solid()
    accent.fill.fore_color.rgb = GT_ORANGE
    accent.line.fill.background()

    # Add GroundTruth AI Logo Text
    logo_box = slide.shapes.add_textbox(Inches(1), Inches(1.5), Inches(8), Inches(1))
    logo_frame = logo_box.text_frame
    logo_frame.text = "GroundTruth AI"
    logo_p = logo_frame.paragraphs[0]
    logo_p.font.size = Pt(48)
    logo_p.font.bold = True
    logo_p.font.color.rgb = RGBColor(255, 255, 255)
    logo_p.alignment = PP_ALIGN.CENTER

    # Add title
    title_box = slide.shapes.add_textbox(Inches(1), Inches(3), Inches(8), Inches(1.5))
    title_frame = title_box.text_frame
    title_frame.text = "Campaign Analytics Report"
    title_p = title_frame.paragraphs[0]
    title_p.font.size = Pt(44)
    title_p.font.bold = True
    title_p.font.color.rgb = RGBColor(255, 255, 255)
    title_p.alignment = PP_ALIGN.CENTER

    # Add subtitle
    subtitle_box = slide.shapes.add_textbox(
        Inches(1), Inches(4.5), Inches(8), Inches(1)
    )
    subtitle_frame = subtitle_box.text_frame
    subtitle_frame.text = "AI-Powered Marketing Insights"
    subtitle_p = subtitle_frame.paragraphs[0]
    subtitle_p.font.size = Pt(24)
    subtitle_p.font.color.rgb = RGBColor(255, 255, 255)
    subtitle_p.alignment = PP_ALIGN.CENTER

    # Add date in white on orange bar
    date_box = slide.shapes.add_textbox(Inches(1), Inches(6.8), Inches(8), Inches(0.7))
    date_frame = date_box.text_frame
    date_frame.text = f"Generated: {datetime.now().strftime('%B %d, %Y')}"
    date_p = date_frame.paragraphs[0]
    date_p.font.size = Pt(16)
    date_p.font.color.rgb = RGBColor(255, 255, 255)
    date_p.alignment = PP_ALIGN.CENTER
    date_frame.vertical_anchor = 1  # Middle

    # Slide 2: Executive Summary
    slide = prs.slides.add_slide(prs.slide_layouts[6])

    # Title
    title_box = slide.shapes.add_textbox(
        Inches(0.5), Inches(0.5), Inches(9), Inches(0.8)
    )
    title_frame = title_box.text_frame
    title_frame.text = "Executive Summary"
    title_p = title_frame.paragraphs[0]
    title_p.font.size = Pt(36)
    title_p.font.bold = True
    title_p.font.color.rgb = GT_BLUE

    # Orange underline
    line = slide.shapes.add_shape(1, Inches(0.5), Inches(1.3), Inches(9), Inches(0.1))
    line.fill.solid()
    line.fill.fore_color.rgb = GT_ORANGE
    line.line.fill.background()

    # Summary content
    content_box = slide.shapes.add_textbox(
        Inches(0.5), Inches(2), Inches(9), Inches(4.5)
    )
    content_frame = content_box.text_frame
    content_frame.word_wrap = True
    content_frame.text = insights.get("executive_summary", "No summary available.")
    content_p = content_frame.paragraphs[0]
    content_p.font.size = Pt(20)
    content_p.font.color.rgb = GT_DARK_GRAY
    content_p.line_spacing = 1.5

    # Slide 3: KPIs
    slide = prs.slides.add_slide(prs.slide_layouts[6])

    # Title
    title_box = slide.shapes.add_textbox(
        Inches(0.5), Inches(0.5), Inches(9), Inches(0.8)
    )
    title_frame = title_box.text_frame
    title_frame.text = "Key Performance Indicators"
    title_p = title_frame.paragraphs[0]
    title_p.font.size = Pt(36)
    title_p.font.bold = True
    title_p.font.color.rgb = GT_BLUE

    # Orange underline
    line = slide.shapes.add_shape(1, Inches(0.5), Inches(1.3), Inches(9), Inches(0.1))
    line.fill.solid()
    line.fill.fore_color.rgb = GT_ORANGE
    line.line.fill.background()

    # KPIs in 2x2 grid
    kpi_list = [
        ("Impressions", f"{kpis.get('total_impressions', 0):,}"),
        ("Clicks", f"{kpis.get('total_clicks', 0):,}"),
        ("Total Spend", f"${kpis.get('total_spend', 0):,.2f}"),
        ("CTR", f"{kpis.get('ctr', 0)}%"),
    ]

    for i, (label, value) in enumerate(kpi_list):
        x = Inches(0.8) + (i % 2) * Inches(4.5)
        y = Inches(2.5) + (i // 2) * Inches(2.5)

        # KPI Box
        kpi_box = slide.shapes.add_shape(1, x, y, Inches(4), Inches(2))
        kpi_box.fill.solid()
        kpi_box.fill.fore_color.rgb = RGBColor(248, 250, 252)
        kpi_box.line.color.rgb = RGBColor(226, 232, 240)
        kpi_box.line.width = Pt(2)

        # Orange left border
        left_border = slide.shapes.add_shape(1, x, y, Inches(0.15), Inches(2))
        left_border.fill.solid()
        left_border.fill.fore_color.rgb = GT_ORANGE
        left_border.line.fill.background()

        # Value
        value_box = slide.shapes.add_textbox(
            x + Inches(0.3), y + Inches(0.3), Inches(3.7), Inches(1)
        )
        value_frame = value_box.text_frame
        value_frame.text = value
        value_p = value_frame.paragraphs[0]
        value_p.font.size = Pt(36)
        value_p.font.bold = True
        value_p.font.color.rgb = GT_BLUE
        value_p.alignment = PP_ALIGN.CENTER

        # Label
        label_box = slide.shapes.add_textbox(
            x + Inches(0.3), y + Inches(1.3), Inches(3.7), Inches(0.5)
        )
        label_frame = label_box.text_frame
        label_frame.text = label.upper()
        label_p = label_frame.paragraphs[0]
        label_p.font.size = Pt(14)
        label_p.font.color.rgb = GT_LIGHT_GRAY
        label_p.alignment = PP_ALIGN.CENTER

    # Slide 4+: Charts
    for idx, chart_path in enumerate(chart_paths):
        slide = prs.slides.add_slide(prs.slide_layouts[6])

        # Title
        title_box = slide.shapes.add_textbox(
            Inches(0.5), Inches(0.5), Inches(9), Inches(0.8)
        )
        title_frame = title_box.text_frame
        title_frame.text = f"Visual Analysis {idx + 1}"
        title_p = title_frame.paragraphs[0]
        title_p.font.size = Pt(36)
        title_p.font.bold = True
        title_p.font.color.rgb = GT_BLUE

        # Orange underline
        line = slide.shapes.add_shape(
            1, Inches(0.5), Inches(1.3), Inches(9), Inches(0.1)
        )
        line.fill.solid()
        line.fill.fore_color.rgb = GT_ORANGE
        line.line.fill.background()

        # Chart image
        slide.shapes.add_picture(chart_path, Inches(0.8), Inches(2), width=Inches(8.4))

    # Slide: Insights
    slide = prs.slides.add_slide(prs.slide_layouts[6])

    # Title
    title_box = slide.shapes.add_textbox(
        Inches(0.5), Inches(0.5), Inches(9), Inches(0.8)
    )
    title_frame = title_box.text_frame
    title_frame.text = "📊 Key Insights"
    title_p = title_frame.paragraphs[0]
    title_p.font.size = Pt(36)
    title_p.font.bold = True
    title_p.font.color.rgb = GT_BLUE

    # Orange underline
    line = slide.shapes.add_shape(1, Inches(0.5), Inches(1.3), Inches(9), Inches(0.1))
    line.fill.solid()
    line.fill.fore_color.rgb = GT_ORANGE
    line.line.fill.background()

    # Insights
    content_box = slide.shapes.add_textbox(Inches(0.5), Inches(2), Inches(9), Inches(5))
    content_frame = content_box.text_frame
    content_frame.word_wrap = True

    for insight in insights.get("insights", []):
        p = content_frame.add_paragraph()
        p.text = insight
        p.font.size = Pt(18)
        p.font.color.rgb = GT_DARK_GRAY
        p.level = 0
        p.space_after = Pt(12)

    # Slide: Recommendations
    slide = prs.slides.add_slide(prs.slide_layouts[6])

    # Title
    title_box = slide.shapes.add_textbox(
        Inches(0.5), Inches(0.5), Inches(9), Inches(0.8)
    )
    title_frame = title_box.text_frame
    title_frame.text = "💡 Strategic Recommendations"
    title_p = title_frame.paragraphs[0]
    title_p.font.size = Pt(36)
    title_p.font.bold = True
    title_p.font.color.rgb = GT_BLUE

    # Orange underline
    line = slide.shapes.add_shape(1, Inches(0.5), Inches(1.3), Inches(9), Inches(0.1))
    line.fill.solid()
    line.fill.fore_color.rgb = GT_ORANGE
    line.line.fill.background()

    # Recommendations
    content_box = slide.shapes.add_textbox(Inches(0.5), Inches(2), Inches(9), Inches(5))
    content_frame = content_box.text_frame
    content_frame.word_wrap = True

    for rec in insights.get("recommendations", []):
        p = content_frame.add_paragraph()
        p.text = rec
        p.font.size = Pt(18)
        p.font.color.rgb = GT_DARK_GRAY
        p.level = 0
        p.space_after = Pt(12)

    prs.save(str(output_path))
    return str(output_path)
