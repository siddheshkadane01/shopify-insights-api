"""
Shopify routes for the Insights-Fetcher app.
"""
from fastapi import APIRouter, HTTPException, status, Request
from pydantic import BaseModel
from app.services.shopify_scraper import fetch_brand_insights
from app.utils.validator import is_valid_shopify_store

class InsightsRequest(BaseModel):
    website_url: str

router = APIRouter()

@router.post("/fetch-insights")
async def fetch_insights(request: InsightsRequest):
    """Fetch insights for a Shopify store."""
    url = request.website_url
    if not is_valid_shopify_store(url):
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid or inaccessible Shopify store.")
    try:
        insights = fetch_brand_insights(url)
        return insights
    except Exception as e:
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail=str(e))
