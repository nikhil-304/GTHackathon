# GroundTruth AI - Campaign Analytics Report Generator

**AI-Powered Marketing Insights for Campaign Performance**

A professional reporting tool that transforms CSV campaign data into branded PDF reports with AI-generated insights, built for GroundTruth AI Hackathon.

## 🎨 Features

- **GroundTruth AI Branding** - Professional branded reports with authentic company colors (#24D3AE teal, #C4FE24 lime, #18303D dark)
- **PDF Reports** - Generate beautiful, clean PDF reports with embedded GroundTruth logo
- **AI Insights** - Powered by Google Gemini for intelligent analysis (optional)
- **Beautiful Visualizations** - Auto-generated charts using Plotly
- **Professional Design** - Clean structure with strong visual hierarchy, no gradients
- **Easy to Use** - Simple drag-and-drop CSV upload interface

## Tech Stack
- **Frontend**: React 19, TypeScript, Vite, Tailwind CSS v4
- **Backend**: FastAPI, Python, Pandas, Plotly, WeasyPrint
- **AI**: Google Gemini (via google-generativeai) - Optional, with smart fallback

## Setup & Run

### Prerequisites
- Node.js & npm
- Python 3.8+
- Google API Key (optional, for AI insights - [Get it here](https://makersuite.google.com/app/apikey))

### Backend Setup
1. Navigate to backend:
   ```bash
   cd backend
   ```
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. **Setup API Key (IMPORTANT):**
   
   The app works without an API key (uses fallback insights), but for real AI-powered analysis:
   
   ```bash
   # Copy the example file to create your .env file
   cp .env.example .env
   ```
   
   Then edit `backend/.env` and add your actual Google API key:
   ```
   GOOGLE_API_KEY=your_actual_api_key_here
   ```
   
   **Where is the .env file?**
   - Location: `backend/.env` (in the backend folder, NOT the root folder)
   - The file should be at the same level as `requirements.txt`
   - Get your API key from: https://makersuite.google.com/app/apikey
   
4. Run server:
   ```bash
   uvicorn app.main:app --reload
   ```
   Server runs at http://localhost:8000

### Frontend Setup
1. Navigate to frontend:
   ```bash
   cd frontend
   ```
2. Install dependencies:
   ```bash
   npm install
   ```
3. Run dev server:
   ```bash
   npm run dev
   ```
   App runs at http://localhost:5173 (or 5174 if 5173 is in use)

## Usage
1. Open http://localhost:5173 in your browser
2. Upload a CSV file (sample provided in `backend/app/sample_data/sample.csv`)
3. Click "Generate Report" - AI will analyze your data
4. View insights and download the branded PDF report

## GroundTruth AI Brand Colors

The application uses authentic GroundTruth AI brand colors from their official logo:
- **Teal**: `#24D3AE` - Primary accent color
- **Lime Green**: `#C4FE24` - Secondary accent color
- **Light Green**: `#E7FBA8` - Gradient start
- **Dark Blue-Gray**: `#18303D` - Text and logo color

No orange or incorrect colors are used - all colors match the official SVG logo gradient.
