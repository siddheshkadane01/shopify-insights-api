"""
Main entry point for the FastAPI Shopify Store Insights-Fetcher app.
"""
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.routes import shopify

app = FastAPI(
    title="Shopify Store Insights-Fetcher",
    description="A FastAPI backend service that extracts comprehensive insights from Shopify stores",
    version="1.0.0"
)

# Add CORS middleware for frontend integration
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In production, replace with specific domains
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def root():
    """Root endpoint."""
    return {
        "message": "Welcome to the Shopify Store Insights-Fetcher API!",
        "docs": "/docs",
        "version": "1.0.0"
    }

# Register Shopify router
app.include_router(shopify.router, prefix="", tags=["Shopify"])
