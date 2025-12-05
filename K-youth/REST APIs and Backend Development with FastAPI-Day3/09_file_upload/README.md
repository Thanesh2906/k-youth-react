# File Upload

This example demonstrates how to handle file uploads in FastAPI.

## What you'll learn:

- Single and multiple file uploads
- File validation (type and size)
- File storage and management
- Form data with file uploads
- File download and deletion

## How to run:

```bash
cd 09_file_upload
uvicorn main:app --reload
```

## Features:

- File type validation (txt, pdf, png, jpg, jpeg, gif, doc, docx)
- File size limit (5MB)
- Unique filename generation
- File metadata tracking
- Upload statistics

## Test the endpoints:

### Single file upload

`POST /upload` - Upload a single file

### Multiple files upload

`POST /upload-multiple` - Upload multiple files (max 10)

### Upload with form data

`POST /upload-with-data` - Upload file with additional form data

### Get uploaded files

`GET /files` - List all uploaded files

### Get file info

`GET /files/1` - Get info for file with ID 1

### Download file

`GET /download/1` - Download file with ID 1

### Delete file

`DELETE /files/1` - Delete file with ID 1

### Get statistics

`GET /stats` - Get upload statistics

## File storage:

- Files are stored in the `uploads/` directory
- Original filenames are preserved in metadata
- Files are saved with unique UUID names to prevent conflicts

## Testing with curl:

```bash
# Upload single file
curl -X POST "http://localhost:8000/upload" \
  -F "file=@/path/to/your/file.txt"

# Upload with form data
curl -X POST "http://localhost:8000/upload-with-data" \
  -F "title=My Document" \
  -F "description=Test file" \
  -F "file=@/path/to/your/file.txt"
```

## Validation rules:

- Maximum file size: 5MB
- Allowed extensions: .txt, .pdf, .png, .jpg, .jpeg, .gif, .doc, .docx
- Maximum 10 files for multiple upload
