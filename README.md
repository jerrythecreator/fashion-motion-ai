# Fashion Motion AI

Automated pipeline to turn e-commerce static images into high-fashion runway videos using Firecrawl and Veo.

## Architecture

- **Backend:** Python FastAPI (`apps/api`)
  - **Firecrawl:** Scrapes product images from any URL.
  - **Veo Service:** Orchestrates Video Generation (Vertex AI / Veo / Alternatives).
  - **Google Drive:** Uploads results automatically.
- **Frontend:** Next.js Dashboard (`apps/web`)
- **SDK:** TypeScript Client (`packages/sdk`)

## Setup

1. `cd apps/api` && `pip install -r requirements.txt`
2. Set ENV variables: `FIRECRAWL_API_KEY`, `VEO_API_KEY` (or Google Cloud Creds), `STRIPE_KEY`.
3. Run: `uvicorn app.main:app --reload`

## Usage

POST `/api/v1/generate` with `{ collection_url: "..." }`.
