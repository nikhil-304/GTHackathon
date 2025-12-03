# InsightForge Setup Guide

## 🚀 Quick Start

### 1. Backend Setup

1. **Navigate to backend directory:**
   ```bash
   cd backend
   ```

2. **Create virtual environment (recommended):**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Setup environment variables:**
   - Copy `.env.example` to `.env`:
     ```bash
     cp .env.example .env
     ```
   - Edit `.env` and add your Google API key:
     ```
     GOOGLE_API_KEY=your_actual_api_key_here
     ```
   - Get your API key from: https://makersuite.google.com/app/apikey

5. **Run the backend server:**
   ```bash
   uvicorn app.main:app --reload
   ```
   Server will run at `http://localhost:8000`

### 2. Frontend Setup

1. **Navigate to frontend directory:**
   ```bash
   cd frontend
   ```

2. **Install dependencies:**
   ```bash
   npm install
   ```

3. **Run the development server:**
   ```bash
   npm run dev
   ```
   App will run at `http://localhost:5173`

## 🔑 Getting Google API Key

1. Go to https://makersuite.google.com/app/apikey
2. Sign in with your Google account
3. Click "Create API Key"
4. Copy the key and paste it in your `.env` file

**Note:** The app will work without an API key but will use fallback insights instead of AI-generated ones.

## 📝 Usage

1. Open `http://localhost:5173` in your browser
2. Upload a CSV file with campaign data (sample provided in `backend/app/sample_data/sample.csv`)
3. Click "Generate Report"
4. Preview the AI insights
5. Download the PDF report

## 🐛 Troubleshooting

### Frontend shows plain HTML without styling
- Make sure you installed dependencies: `npm install`
- Check if `postcss.config.js` exists in the frontend folder
- Restart the dev server: `Ctrl+C` then `npm run dev`

### Download not working
- Clear browser cache
- Check if reports folder exists: `backend/app/reports/`
- Verify backend is running on port 8000

### PDF generation fails
- Install system dependencies for WeasyPrint:
  - **Windows:** Install GTK from https://github.com/tschoonj/GTK-for-Windows-Runtime-Environment-Installer
  - **Mac:** `brew install cairo pango gdk-pixbuf libffi`
  - **Linux:** `sudo apt-get install python3-dev python3-pip python3-setuptools python3-wheel python3-cffi libcairo2 libpango-1.0-0 libpangocairo-1.0-0 libgdk-pixbuf2.0-0 libffi-dev shared-mime-info`

### API Key not loading
- Make sure `.env` file is in the `backend` directory (not `backend/app`)
- Check that `python-dotenv` is installed
- Restart the backend server after adding the key

## 📂 Project Structure

```
GroundTruthAI-Hackathon/
├── backend/
│   ├── .env.example          # Template for environment variables
│   ├── .env                  # Your actual environment variables (create this)
│   ├── requirements.txt      # Python dependencies
│   └── app/
│       ├── main.py          # FastAPI application
│       ├── templates/       # PDF templates
│       ├── utils/           # Helper functions
│       └── sample_data/     # Sample CSV files
├── frontend/
│   ├── postcss.config.js    # PostCSS configuration (required)
│   ├── tailwind.config.js   # Tailwind CSS configuration
│   ├── package.json         # Node dependencies
│   └── src/
│       ├── components/      # React components
│       ├── pages/          # Page components
│       └── services/       # API services
└── .gitignore              # Git ignore rules
```

## 🎨 Design Changes

All gradients have been removed for a clean, professional look:
- Solid color backgrounds
- Clear visual hierarchy
- Professional borders and shadows
- Improved readability

## 📧 Support

For issues or questions, check the code comments or create an issue in the repository.
