from firecrawl import FirecrawlApp
from typing import List
import os

class FirecrawlService:
    def __init__(self):
        self.app = FirecrawlApp(api_key=os.getenv("FIRECRAWL_API_KEY"))

    def scrape_product_images(self, url: str) -> List[str]:
        """
        Scrapes a product or collection page and extracts high-res image URLs.
        Uses Firecrawl's extraction capabilities.
        """
        prompt = "Extract all product image URLs. Focus on high-resolution main product shots suitable for video generation. Ignore thumbnails and icons."
        
        try:
            # We use scrape with extract to get structured data immediately
            response = self.app.scrape_url(url, params={
                "extractorOptions": {
                    "mode": "llm-extraction",
                    "extractionPrompt": prompt,
                    "extractionSchema": {
                        "type": "object",
                        "properties": {
                            "images": {
                                "type": "array",
                                "items": {"type": "string"}
                            }
                        }
                    }
                }
            })
            
            if response and 'data' in response and 'llm_extraction' in response['data']:
                return response['data']['llm_extraction'].get('images', [])
            return []
            
        except Exception as e:
            print(f"Firecrawl Error: {e}")
            return []
