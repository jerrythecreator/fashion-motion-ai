from fastapi import APIRouter, HTTPException, BackgroundTasks
from pydantic import BaseModel
from typing import List
from app.services.firecrawl_service import FirecrawlService
from app.services.veo_service import VeoService
from app.services.drive_service import DriveService

router = APIRouter()

class GenerateRequest(BaseModel):
    collection_url: str
    brand_style: str = "luxury, minimalist, slow motion"
    drive_folder_id: str

class GenerateResponse(BaseModel):
    status: str
    message: str
    image_count: int

def process_pipeline(request: GenerateRequest):
    firecrawl = FirecrawlService()
    veo = VeoService()
    drive = DriveService()
    
    print(f"Starting pipeline for {request.collection_url}")
    
    # 1. Scrape
    images = firecrawl.scrape_product_images(request.collection_url)
    print(f"Found {len(images)} images")
    
    for idx, img in enumerate(images):
        # 2. Generate Prompt & Video
        prompt = veo.generate_prompt_for_brand(img, request.brand_style)
        video_url = veo.image_to_video(img, prompt)
        
        # 3. Upload
        if video_url:
            file_name = f"fashion_motion_{idx}.mp4"
            drive.upload_video_from_url(video_url, request.drive_folder_id, file_name)

@router.post("/generate", response_model=GenerateResponse)
async def generate_videos(request: GenerateRequest, background_tasks: BackgroundTasks):
    """
    Starts the Fashion Motion pipeline: URL -> Firecrawl -> Veo -> Drive.
    """
    # Quick scrape check to count images (optional, or just fire background)
    # images = FirecrawlService().scrape_product_images(request.collection_url)
    
    background_tasks.add_task(process_pipeline, request)
    
    return GenerateResponse(
        status="processing",
        message="Pipeline started in background. Videos will appear in Drive.",
        image_count=0 # Placeholder
    )
