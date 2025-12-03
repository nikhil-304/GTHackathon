# InsightForge: The Automated Reporting Engine

> **Tagline:** A full-stack AI-powered reporting engine that transforms raw CSV campaign logs into beautifully designed, executive-ready PDF or PPTX insights in under one minute.

---

# 1. The Problem (Real World Scenario)
--------------------------------------

**Context:** In AdTech, Account Managers spend hours every week downloading CSV exports, creating charts manually, and writing summaries for clients. Every report is built from scratch, causing delays and inconsistent output.

**The Pain Point:** This repetitive workflow slows down decision-making. If a campaign underperforms, the delay in reporting may mean wasted spend for days before action is taken.

**My Solution:** I built **InsightForge**, an automated reporting engine. The user uploads a CSV, and within seconds receives a fully analyzed, beautifully designed PDF (or PPTX fallback) containing KPIs, charts, insights, and anomalies — all generated automatically.

---

# 2. Expected End Result
------------------------

**For the User:**

**Input:** Upload a raw CSV file
**Action:** Click “Generate Report”
**Output:** A professionally formatted PDF or PPTX containing:

- KPI Cards
- Time-series and category-based charts
- Top-performing locations
- Executive summary
- Key insights
- Recommendations
- Anomalies

The output is consistent and ready for client communication.

---

# 3. Technical Approach
-----------------------

I wanted to build something that feels production-ready, not just a demo script. So I built a clean full-stack pipeline that handles ingestion, processing, AI, and reporting.

### System Architecture (High-Level)

1. **Frontend (React + TypeScript + Vite + TailwindCSS):**
   Simple UI where users upload CSV files and download the final report.

2. **Backend (FastAPI + Python):**
   Handles all data ingestion, analysis, chart generation, report rendering, and AI integration.

3. **Data Analysis (Pandas + Plotly):**
   Extracts KPIs, identifies patterns, and generates modern charts.

4. **AI Layer (LLM Wrapper):**
   Uses Gemini / Groq / OpenAI (model-agnostic) to generate:
   - executive summaries
   - insights
   - recommendations
   - anomaly descriptions

   Insights are always grounded in actual data due to strict structured prompts.

5. **Reporting Layer:**
   **Primary:** HTML + TailwindCSS rendered to PDF via WeasyPrint
   **Fallback:** PPTX generated through python-pptx
   This ensures the user always receives a report, even if PDF generation fails.

---

# 4. Tech Stack
---------------

**Frontend:**
React, TypeScript, Vite, TailwindCSS, Axios

**Backend:**
FastAPI, Pandas, Plotly, Jinja2, WeasyPrint, python-pptx, uuid, dotenv, Uvicorn

**AI Models:**
Gemini / Groq / OpenAI (interchangeable)

**Other:**
Modular utilities, safe file handling, strict JSON prompts, chart export pipeline

---

# 5. Challenges & Learnings
---------------------------

**Challenge 1: Ensuring Report Generation Never Fails**
PDF generation can break if HTML or CSS dependencies fail.
**Solution:** Implemented a full PPTX fallback layer so the report is always produced.

**Challenge 2: AI Hallucinations**
LLMs sometimes produce insights not grounded in the data.
**Solution:** Used strict JSON prompts and validated all insights against the computed KPIs.

---

# 6. Visual Proof
-----------------

Here’s what the system generates:

- Clean charts using Plotly
- A structured report with KPI cards, charts, and insights
- A consistent design theme for professional presentation
- PDF as primary output, PPTX as fallback

---

# 7. How to Run
---------------

**Backend**

`cd backend` \
`pip install -r requirements.txt` \
`uvicorn app.main:app --reload`\



**Frontend**

`cd frontend` \
`npm install` \
`npm run dev`


Open the URL shown in terminal to upload a CSV and generate the report.

---

# 8. Folder Structure
---------------------

A simple, clear full-stack layout:

**frontend/** – React app with pages, components, services, and TailwindCSS \
**backend/** – FastAPI app with analysis, chart generation, PDF/PPTX report generation, templates, and sample data \
**reports/** – automatically generated reports \
**templates/** – HTML templates for PDF rendering

---

# 9. Summary
------------

**InsightForge** completely automates reporting for H-001.
A slow, manual workflow becomes a fast, consistent, AI-driven pipeline.

Upload a CSV -> wait a moment -> download a polished report.

This improves accuracy, reduces workload, and gives Account Managers more time to focus on client strategy.


