from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
from pydantic import BaseModel
import uuid
import sys

from .utils.csv_loader import save_upload_file, load_csv
from .utils.analyzer import analyze_data
from .utils.charts import generate_charts
from .utils.llm_client import generate_insights
from .utils.pdf_template_renderer import render_pdf
from .utils.file_utils import REPORTS_DIR
from .utils.logging_utils import logger

app = FastAPI(title="GroundTruth AI - Campaign Analytics API")


# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


class GenerateRequest(BaseModel):
    file_id: str


@app.get("/")
async def root():
    logger.section("ROOT ENDPOINT ACCESSED")
    return {
        "message": "GroundTruth AI Campaign Analytics API is running.",
        "docs": "Visit /docs for API documentation",
    }


@app.post("/upload")
async def upload_csv(file: UploadFile = File(...)):
    logger.section(f"📁 CSV UPLOAD STARTED")
    logger.info(f"Filename: {file.filename}")
    try:
        file_id = save_upload_file(file)
        logger.success(f"✅ CSV Uploaded Successfully")
        logger.data("File ID", file_id)
        return {"file_id": file_id}
    except Exception as e:
        logger.error(f"CSV Upload Failed: {str(e)}")
        raise HTTPException(status_code=500, detail=f"Upload failed: {str(e)}")


@app.post("/generate-report")
async def generate_report(request: GenerateRequest):
    file_id = request.file_id
    logger.header(f"🚀 REPORT GENERATION STARTED - File ID: {file_id}")

    # Step 1: Load CSV Data
    logger.step(1, 5, "Loading CSV data")
    try:
        df = load_csv(file_id)
        logger.success(f"CSV Loaded Successfully")
        logger.data("Rows", len(df))
        logger.data("Columns", len(df.columns))
        logger.analysis("Column Names", list(df.columns))
    except Exception as e:
        logger.error(f"Failed to load CSV: {str(e)}")
        raise HTTPException(status_code=404, detail=f"CSV not found: {str(e)}")

    # Step 2: Analyze Data
    logger.step(2, 5, "Analyzing campaign data")
    try:
        analysis_result = analyze_data(df)
        kpis = analysis_result["kpis"]
        logger.success("✅ Analysis Complete - KPIs calculated")
        
        # Log individual KPIs
        logger.analysis("Key Performance Indicators", [
            f"Impressions: {kpis.get('total_impressions', 0):,}",
            f"Clicks: {kpis.get('total_clicks', 0):,}",
            f"Spend: ${kpis.get('total_spend', 0):,.2f}",
            f"CTR: {kpis.get('ctr', 0)}%",
            f"CPC: ${kpis.get('cpc', 0):.2f}",
            f"Conversions: {kpis.get('total_conversions', 0):,}",
            f"Conversion Rate: {kpis.get('conversion_rate', 0)}%",
        ])
        
        # Log anomalies if found
        if analysis_result.get("anomalies"):
            logger.analysis("Anomalies Detected", analysis_result["anomalies"])
        
        # Log data-driven insights
        if analysis_result.get("data_insights"):
            logger.analysis("Data Insights", analysis_result["data_insights"][:3])
            
    except Exception as e:
        logger.error(f"Analysis Failed: {str(e)}")
        raise HTTPException(status_code=500, detail=f"Analysis failed: {str(e)}")

    # Step 3: Generate Charts
    logger.step(3, 5, "Generating visualizations")
    try:
        report_id = str(uuid.uuid4())
        assets_dir = REPORTS_DIR / report_id / "assets"
        chart_paths = generate_charts(df, assets_dir)
        logger.success(f"✅ Charts Generated Successfully")
        logger.data("Chart Count", len(chart_paths))
        logger.analysis("Generated Charts", [f"{i+1}. {str(p).split('/')[-1]}" for i, p in enumerate(chart_paths)])
    except Exception as e:
        logger.error(f"Chart Generation Failed: {str(e)}")
        raise HTTPException(
            status_code=500, detail=f"Chart generation failed: {str(e)}"
        )

    # Step 4: AI Insights Generation
    logger.step(4, 5, "Generating AI insights with Google Gemini")
    try:
        insights = generate_insights(kpis, analysis_result)
        
        # Check if AI-generated or data-driven
        is_ai = insights.get("is_ai_generated", False)
        source = insights.get("source", "unknown")
        
        if is_ai:
            logger.success("✅ AI Insights Generated (Google Gemini)")
        else:
            logger.info(f"📊 Data-Driven Insights Generated (Analysis-Based)")
        
        logger.data("Source", "AI (Gemini)" if is_ai else "Data Analysis")
        logger.analysis("Executive Summary", [insights['executive_summary'][:150] + "..."])
        logger.analysis("Key Insights", insights.get('insights', [])[:3])
        logger.analysis("Recommendations", insights.get('recommendations', [])[:2])
        
    except Exception as e:
        logger.error(f"Insight Generation Failed: {str(e)} - Using fallback")
        # Create fallback insights
        insights = {
            "executive_summary": "Campaign analysis completed. Unable to generate full insights.",
            "insights": ["Data analysis available in KPIs"],
            "recommendations": ["Review the generated report for insights"],
            "anomalies": [],
            "source": "fallback",
            "is_ai_generated": False,
        }

    # Step 5: Generate PDF Report
    logger.step(5, 5, "Generating PDF report with GroundTruth AI branding")
    output_filename = f"report_{report_id}.pdf"
    output_path = REPORTS_DIR / output_filename

    try:
        render_pdf(kpis, insights, chart_paths, output_path)
        file_size_kb = output_path.stat().st_size / 1024
        logger.success("✅ PDF REPORT GENERATED SUCCESSFULLY!")
        logger.data("Filename", output_filename)
        logger.data("File Size", f"{file_size_kb:.2f} KB")
        logger.data("Location", str(output_path))
    except Exception as e:
        logger.error(f"PDF Generation Failed: {str(e)}")
        raise HTTPException(status_code=500, detail=f"PDF generation failed: {str(e)}")

    logger.header("🎉 REPORT GENERATION COMPLETE - Ready for download!")

    return {
        "report_id": output_filename,
        "file_type": "pdf",
        "preview_insights": insights,
    }


@app.get("/download/{filename}")
async def download_report(filename: str):
    logger.section(f"📥 DOWNLOAD REQUEST")
    logger.data("Filename", filename)

    # Security check: ensure filename is just a name, not a path
    if "/" in filename or "\\" in filename:
        logger.error(f"Invalid filename - path traversal attempt blocked")
        raise HTTPException(status_code=400, detail="Invalid filename")

    file_path = REPORTS_DIR / filename
    if not file_path.exists():
        logger.error(f"File not found: {filename}")
        raise HTTPException(status_code=404, detail="File not found")

    if not filename.endswith(".pdf"):
        logger.error(f"Only PDF files are supported")
        raise HTTPException(status_code=400, detail="Only PDF files are supported")

    logger.success(f"✅ Sending file: {filename}")
    return FileResponse(
        file_path,
        filename=filename,
        media_type="application/pdf",
        headers={"Content-Disposition": f"attachment; filename={filename}"},
    )
