import pandas as pd
from fastapi import UploadFile, HTTPException
import shutil
from pathlib import Path
import uuid
from .file_utils import SAMPLE_DATA_DIR

def save_upload_file(upload_file: UploadFile) -> str:
    try:
        file_id = str(uuid.uuid4())
        file_extension = Path(upload_file.filename).suffix
        if file_extension.lower() != ".csv":
            raise HTTPException(status_code=400, detail="Invalid file type. Only CSV allowed.")

        file_path = SAMPLE_DATA_DIR / f"{file_id}.csv"

        with open(file_path, "wb") as buffer:
            shutil.copyfileobj(upload_file.file, buffer)

        return file_id
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Could not save file: {str(e)}")

def load_csv(file_id: str) -> pd.DataFrame:
    file_path = SAMPLE_DATA_DIR / f"{file_id}.csv"
    if not file_path.exists():
        raise HTTPException(status_code=404, detail="File not found")

    try:
        df = pd.read_csv(file_path)
        # Basic normalization: strip whitespace from headers
        df.columns = df.columns.str.strip()
        return df
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error loading CSV: {str(e)}")
