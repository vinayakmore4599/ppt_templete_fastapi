"""
FastAPI Server for PowerPoint Generation
Provides REST API endpoints for template management and PPTX generation
"""

from fastapi import FastAPI, HTTPException, UploadFile, File
from fastapi.responses import FileResponse, JSONResponse
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List, Dict, Any, Optional
import os
import uuid
import shutil
from datetime import datetime
from pptx_gen import PPTXProcessor


# Initialize FastAPI app
app = FastAPI(
    title="PPT Generation API",
    description="API for PowerPoint template processing and generation",
    version="1.0.0"
)

# Configure CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In production, specify your frontend URL
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Directories
TEMPLATES_DIR = "templates"
OUTPUT_DIR = "generated"
os.makedirs(TEMPLATES_DIR, exist_ok=True)
os.makedirs(OUTPUT_DIR, exist_ok=True)

# Initialize PPTX Processor
pptx_processor = PPTXProcessor(templates_dir=TEMPLATES_DIR)

# Store for sessions (in production, use a database)
sessions = {}


# Pydantic Models
class PlaceholderUpdate(BaseModel):
    id: int
    instruction: str


class GenerateRequest(BaseModel):
    template_name: str
    placeholders: List[PlaceholderUpdate]
    api_key: str
    model: Optional[str] = "sonar"
    api_url: Optional[str] = "https://api.perplexity.ai/chat/completions"


class TemplateInfo(BaseModel):
    name: str
    size: int
    path: str


class PlaceholderInfo(BaseModel):
    id: int
    slide_number: int
    placeholder_name: str
    instruction: str
    shape_name: str
    current_text: str


class ProcessResponse(BaseModel):
    session_id: str
    template_name: str
    placeholders: List[PlaceholderInfo]


# API Endpoints

@app.get("/")
async def root():
    """Root endpoint"""
    return {
        "message": "PowerPoint Generation API",
        "version": "1.0.0",
        "endpoints": {
            "templates": "/api/templates",
            "download_template": "/api/templates/download/{template_name}",
            "upload_template": "/api/templates/upload",
            "process_template": "/api/process",
            "generate_pptx": "/api/generate"
        }
    }


@app.get("/api/templates", response_model=List[TemplateInfo])
async def list_templates():
    """
    List all available PowerPoint templates
    
    Returns:
        List of template information
    """
    try:
        templates = pptx_processor.list_templates()
        return templates
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error listing templates: {str(e)}")


@app.get("/api/templates/download/{template_name}")
async def download_template(template_name: str):
    """
    Download a specific template
    
    Args:
        template_name: Name of the template file
        
    Returns:
        Template file for download
    """
    template_path = os.path.join(TEMPLATES_DIR, template_name)
    
    if not os.path.exists(template_path):
        raise HTTPException(status_code=404, detail="Template not found")
    
    return FileResponse(
        path=template_path,
        filename=template_name,
        media_type="application/vnd.openxmlformats-officedocument.presentationml.presentation"
    )


@app.post("/api/templates/upload")
async def upload_template(file: UploadFile = File(...)):
    """
    Upload a new PowerPoint template
    
    Args:
        file: PowerPoint file to upload
        
    Returns:
        Upload confirmation with template info
    """
    # Validate file extension
    if not file.filename.endswith('.pptx'):
        raise HTTPException(status_code=400, detail="Only .pptx files are allowed")
    
    try:
        # Save the uploaded file
        template_path = os.path.join(TEMPLATES_DIR, file.filename)
        
        with open(template_path, "wb") as buffer:
            shutil.copyfileobj(file.file, buffer)
        
        return {
            "message": "Template uploaded successfully",
            "template_name": file.filename,
            "path": template_path
        }
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error uploading template: {str(e)}")


@app.post("/api/process", response_model=ProcessResponse)
async def process_template(template_name: str):
    """
    Process a template to extract placeholders and generate instructions
    
    Args:
        template_name: Name of the template to process
        
    Returns:
        Session ID and list of placeholders with instructions
    """
    template_path = os.path.join(TEMPLATES_DIR, template_name)
    
    if not os.path.exists(template_path):
        raise HTTPException(status_code=404, detail="Template not found")
    
    try:
        # Extract placeholders
        placeholders = pptx_processor.extract_placeholders(template_path)
        
        # Create a session
        session_id = str(uuid.uuid4())
        sessions[session_id] = {
            'template_name': template_name,
            'template_path': template_path,
            'placeholders': placeholders,
            'created_at': datetime.now().isoformat()
        }
        
        return ProcessResponse(
            session_id=session_id,
            template_name=template_name,
            placeholders=placeholders
        )
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error processing template: {str(e)}")


@app.post("/api/generate")
async def generate_pptx(request: GenerateRequest):
    """
    Generate a PowerPoint presentation using GPT and user-edited instructions
    
    Args:
        request: Generation request with template name, placeholders, and API key
        
    Returns:
        Generated PPTX file for download
    """
    template_path = os.path.join(TEMPLATES_DIR, request.template_name)
    
    if not os.path.exists(template_path):
        raise HTTPException(status_code=404, detail="Template not found")
    
    try:
        # Create updated placeholders list with user instructions
        placeholders = []
        for ph_update in request.placeholders:
            placeholders.append({
                'id': ph_update.id,
                'instruction': ph_update.instruction,
                'slide_number': 1,  # Will be properly mapped
                'placeholder_name': f'placeholder_{ph_update.id}',
                'shape_name': ''
            })
        
        # Re-extract original placeholders to get complete info
        original_placeholders = pptx_processor.extract_placeholders(template_path)
        
        # Merge user instructions with original placeholder data
        for orig_ph in original_placeholders:
            for user_ph in request.placeholders:
                if orig_ph['id'] == user_ph.id:
                    orig_ph['instruction'] = user_ph.instruction
                    break
        
        # Generate content using Perplexity AI
        content_map = pptx_processor.generate_content_with_gpt(
            original_placeholders,
            request.api_key,
            request.model,
            request.api_url
        )
        
        # Generate output filename
        output_filename = f"generated_{datetime.now().strftime('%Y%m%d_%H%M%S')}_{uuid.uuid4().hex[:8]}.pptx"
        output_path = os.path.join(OUTPUT_DIR, output_filename)
        
        # Generate the PPTX
        pptx_processor.generate_pptx(
            template_path,
            original_placeholders,
            content_map,
            output_path
        )
        
        # Return the generated file
        return FileResponse(
            path=output_path,
            filename=output_filename,
            media_type="application/vnd.openxmlformats-officedocument.presentationml.presentation",
            headers={
                "Content-Disposition": f"attachment; filename={output_filename}"
            }
        )
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error generating PPTX: {str(e)}")


@app.get("/api/session/{session_id}")
async def get_session(session_id: str):
    """
    Get session information
    
    Args:
        session_id: Session ID
        
    Returns:
        Session data
    """
    if session_id not in sessions:
        raise HTTPException(status_code=404, detail="Session not found")
    
    return sessions[session_id]


@app.delete("/api/session/{session_id}")
async def delete_session(session_id: str):
    """
    Delete a session
    
    Args:
        session_id: Session ID to delete
        
    Returns:
        Deletion confirmation
    """
    if session_id in sessions:
        del sessions[session_id]
        return {"message": "Session deleted successfully"}
    
    raise HTTPException(status_code=404, detail="Session not found")


@app.get("/health")
async def health_check():
    """Health check endpoint"""
    return {
        "status": "healthy",
        "timestamp": datetime.now().isoformat(),
        "templates_count": len(pptx_processor.list_templates())
    }


# Run the server
if __name__ == "__main__":
    import uvicorn
    uvicorn.run("fastapi_server:app", host="0.0.0.0", port=8000, reload=True)
