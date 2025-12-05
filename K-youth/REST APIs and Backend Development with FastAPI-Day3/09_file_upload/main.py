# 09_file_upload/main.py
# File upload handling in FastAPI

from fastapi import FastAPI, File, UploadFile, HTTPException, Form
from fastapi.responses import FileResponse
from typing import List, Optional
import os
import shutil
from pathlib import Path
import uuid
from datetime import datetime

app = FastAPI(
    title="File Upload Example",
    description="Learning FastAPI - File Upload and Handling",
    version="1.0.0"
)

# Create uploads directory
UPLOAD_DIR = Path("uploads")
UPLOAD_DIR.mkdir(exist_ok=True)

# Allowed file types
ALLOWED_EXTENSIONS = {".txt", ".pdf", ".png", ".jpg", ".jpeg", ".gif", ".doc", ".docx"}
MAX_FILE_SIZE = 5 * 1024 * 1024  # 5MB

# File storage for tracking uploads
uploaded_files = []

def is_allowed_file(filename: str) -> bool:
    return Path(filename).suffix.lower() in ALLOWED_EXTENSIONS

def save_file(file: UploadFile) -> str:
    # Generate unique filename
    file_extension = Path(file.filename).suffix
    unique_filename = f"{uuid.uuid4()}{file_extension}"
    file_path = UPLOAD_DIR / unique_filename
    
    # Save file
    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)
    
    return unique_filename

# Single file upload
@app.post("/upload")
async def upload_file(file: UploadFile = File(...)):
    # Check if file is provided
    if not file.filename:
        raise HTTPException(status_code=400, detail="No file provided")
    
    # Check file extension
    if not is_allowed_file(file.filename):
        raise HTTPException(
            status_code=400,
            detail=f"File type not allowed. Allowed types: {', '.join(ALLOWED_EXTENSIONS)}"
        )
    
    # Check file size
    file_content = await file.read()
    if len(file_content) > MAX_FILE_SIZE:
        raise HTTPException(
            status_code=400,
            detail=f"File too large. Maximum size: {MAX_FILE_SIZE / (1024*1024):.1f}MB"
        )
    
    # Reset file pointer
    file.file.seek(0)
    
    # Save file
    saved_filename = save_file(file)
    
    # Store file info
    file_info = {
        "id": len(uploaded_files) + 1,
        "original_name": file.filename,
        "saved_name": saved_filename,
        "size": len(file_content),
        "content_type": file.content_type,
        "upload_time": datetime.now().isoformat()
    }
    uploaded_files.append(file_info)
    
    return {
        "message": "File uploaded successfully",
        "file_info": file_info
    }

# Multiple files upload
@app.post("/upload-multiple")
async def upload_multiple_files(files: List[UploadFile] = File(...)):
    if not files:
        raise HTTPException(status_code=400, detail="No files provided")
    
    if len(files) > 10:
        raise HTTPException(status_code=400, detail="Too many files. Maximum 10 files allowed")
    
    uploaded_file_infos = []
    
    for file in files:
        if not file.filename:
            continue
            
        if not is_allowed_file(file.filename):
            raise HTTPException(
                status_code=400,
                detail=f"File type not allowed for {file.filename}. Allowed types: {', '.join(ALLOWED_EXTENSIONS)}"
            )
        
        # Check file size
        file_content = await file.read()
        if len(file_content) > MAX_FILE_SIZE:
            raise HTTPException(
                status_code=400,
                detail=f"File {file.filename} too large. Maximum size: {MAX_FILE_SIZE / (1024*1024):.1f}MB"
            )
        
        # Reset file pointer
        file.file.seek(0)
        
        # Save file
        saved_filename = save_file(file)
        
        # Store file info
        file_info = {
            "id": len(uploaded_files) + 1,
            "original_name": file.filename,
            "saved_name": saved_filename,
            "size": len(file_content),
            "content_type": file.content_type,
            "upload_time": datetime.now().isoformat()
        }
        uploaded_files.append(file_info)
        uploaded_file_infos.append(file_info)
    
    return {
        "message": f"Successfully uploaded {len(uploaded_file_infos)} files",
        "files": uploaded_file_infos
    }

# Upload with form data
@app.post("/upload-with-data")
async def upload_with_form_data(
    title: str = Form(...),
    description: Optional[str] = Form(None),
    file: UploadFile = File(...)
):
    if not file.filename:
        raise HTTPException(status_code=400, detail="No file provided")
    
    if not is_allowed_file(file.filename):
        raise HTTPException(
            status_code=400,
            detail=f"File type not allowed. Allowed types: {', '.join(ALLOWED_EXTENSIONS)}"
        )
    
    # Save file
    saved_filename = save_file(file)
    
    # Store file info with form data
    file_info = {
        "id": len(uploaded_files) + 1,
        "original_name": file.filename,
        "saved_name": saved_filename,
        "title": title,
        "description": description,
        "size": file.size,
        "content_type": file.content_type,
        "upload_time": datetime.now().isoformat()
    }
    uploaded_files.append(file_info)
    
    return {
        "message": "File uploaded with data successfully",
        "file_info": file_info
    }

# Get list of uploaded files
@app.get("/files")
def get_uploaded_files():
    return {
        "total_files": len(uploaded_files),
        "files": uploaded_files
    }

# Get specific file info
@app.get("/files/{file_id}")
def get_file_info(file_id: int):
    file_info = next((f for f in uploaded_files if f["id"] == file_id), None)
    if not file_info:
        raise HTTPException(status_code=404, detail="File not found")
    return file_info

# Download file
@app.get("/download/{file_id}")
def download_file(file_id: int):
    file_info = next((f for f in uploaded_files if f["id"] == file_id), None)
    if not file_info:
        raise HTTPException(status_code=404, detail="File not found")
    
    file_path = UPLOAD_DIR / file_info["saved_name"]
    if not file_path.exists():
        raise HTTPException(status_code=404, detail="File not found on disk")
    
    return FileResponse(
        path=file_path,
        filename=file_info["original_name"],
        media_type=file_info["content_type"]
    )

# Delete file
@app.delete("/files/{file_id}")
def delete_file(file_id: int):
    file_info = next((f for f in uploaded_files if f["id"] == file_id), None)
    if not file_info:
        raise HTTPException(status_code=404, detail="File not found")
    
    # Remove from disk
    file_path = UPLOAD_DIR / file_info["saved_name"]
    if file_path.exists():
        file_path.unlink()
    
    # Remove from list
    uploaded_files.remove(file_info)
    
    return {"message": f"File {file_info['original_name']} deleted successfully"}

# Get upload statistics
@app.get("/stats")
def get_upload_stats():
    if not uploaded_files:
        return {"message": "No files uploaded yet"}
    
    total_size = sum(f["size"] for f in uploaded_files)
    file_types = {}
    
    for file_info in uploaded_files:
        ext = Path(file_info["original_name"]).suffix.lower()
        file_types[ext] = file_types.get(ext, 0) + 1
    
    return {
        "total_files": len(uploaded_files),
        "total_size_bytes": total_size,
        "total_size_mb": round(total_size / (1024*1024), 2),
        "file_types": file_types,
        "latest_upload": uploaded_files[-1]["upload_time"] if uploaded_files else None
    }

# Run with: uvicorn main:app --reload 