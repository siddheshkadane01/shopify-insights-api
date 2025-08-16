# 🛍️ Shopify Store Insights-Fetcher API

[![FastAPI](https://img.shields.io/badge/FastAPI-009688?style=for-the-badge&logo=fastapi&logoColor=white)](https://fastapi.tiangolo.com/)
[![Python](https://img.shields.io/badge/Python-3.12+-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://python.org)
[![Docker](https://img.shields.io/badge/Docker-Ready-2496ED?style=for-the-badge&logo=docker&logoColor=white)](https://docker.com)

A powerful FastAPI backend service that extracts comprehensive insights from Shopify stores through intelligent web scraping and API integration.

## ✨ Features

### 🏪 **Complete Store Analysis**
- **📦 Product Catalog**: Full product data from `/products.json` with pagination support
- **🌟 Hero Products**: Featured products from homepage sections
- **📋 Policies**: Privacy, return/refund policy extraction
- **❓ FAQs**: Automated Q&A pair extraction
- **📱 Social Media**: Instagram, Facebook, TikTok handle discovery
- **📞 Contact Info**: Email addresses and phone numbers
- **ℹ️ Brand Information**: About Us page content
- **🔗 Important Links**: Order tracking, contact pages, blogs

### 🛡️ **Robust Error Handling**
- Store validation and accessibility checks
- Graceful handling of invalid URLs
- Comprehensive error responses (401, 500)
- Timeout protection for web requests

### 🏗️ **Production Ready**
- Clean OOP architecture
- Comprehensive documentation
- Docker containerization
- Multiple deployment options
- Automatic API documentation

## 🚀 Quick Start

### Prerequisites
- Python 3.12+
- pip or conda

### Local Development

1. **Clone the repository**
```bash
git clone https://github.com/yourusername/shopify-insights-fetcher.git
cd shopify-insights-fetcher
```

2. **Create virtual environment**
```bash
python -m venv .venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate
```

3. **Install dependencies**
```bash
pip install -r requirements.txt
```

4. **Run the server**
```bash
uvicorn app.main:app --reload
```

5. **Test the API**
```bash
curl -X POST "http://127.0.0.1:8000/fetch-insights" \
  -H "Content-Type: application/json" \
  -d '{"website_url": "https://allbirds.com"}'
```

6. **View API documentation**
Visit `http://127.0.0.1:8000/docs` for interactive Swagger UI

## 📚 API Reference

### Endpoints

#### `GET /`
Welcome endpoint with API information.

**Response:**
```json
{
  "message": "Welcome to the Shopify Store Insights-Fetcher API!",
  "docs": "/docs",
  "version": "1.0.0"
}
```

#### `POST /fetch-insights`
Extract comprehensive insights from a Shopify store.

**Request:**
```json
{
  "website_url": "https://example-store.myshopify.com"
}
```

**Success Response (200):**
```json
{
  "product_catalog": [
    {
      "name": "Product Name",
      "price": "29.99",
      "url": "https://store.com/products/product-name",
      "image": "https://store.com/image.jpg"
    }
  ],
  "hero_products": [
    {
      "name": "Featured Product",
      "url": "https://store.com/products/featured",
      "image": "https://store.com/hero.jpg"
    }
  ],
  "privacy_policy": "Privacy policy content...",
  "return_refund_policy": "Return policy content...",
  "faqs": [
    {
      "question": "How do I return an item?",
      "answer": "You can return items within 30 days..."
    }
  ],
  "social_handles": {
    "instagram": "https://instagram.com/store",
    "facebook": "https://facebook.com/store",
    "tiktok": "https://tiktok.com/@store"
  },
  "contact_details": {
    "emails": ["support@store.com"],
    "phones": ["+1-800-123-4567"]
  },
  "brand_info": "About us content...",
  "important_links": {
    "order_tracking": "https://store.com/track",
    "contact_us": "https://store.com/contact",
    "blogs": "https://store.com/blog"
  }
}
```

**Error Responses:**

- `401 Unauthorized`: Invalid or inaccessible Shopify store
```json
{
  "detail": "Invalid or inaccessible Shopify store."
}
```

- `500 Internal Server Error`: Unexpected server error
```json
{
  "detail": "Error message details"
}
```

## 🏗️ Project Structure

```
shopify-insights-fetcher/
├── app/
│   ├── __init__.py
│   ├── main.py                    # FastAPI application entry point
│   ├── routes/
│   │   ├── __init__.py
│   │   └── shopify.py            # API endpoints
│   ├── services/
│   │   ├── __init__.py
│   │   └── shopify_scraper.py    # Core scraping logic
│   └── utils/
│       ├── __init__.py
│       └── validator.py          # Store validation utilities
├── requirements.txt               # Python dependencies
├── Procfile                      # Heroku deployment config
├── Dockerfile                    # Docker containerization
├── runtime.txt                   # Python version for deployment
├── test_submission.py            # Comprehensive test suite
└── README.md                     # This file
```

## 🚢 Deployment

### Heroku
```bash
# Install Heroku CLI and login
heroku create your-app-name
git push heroku main
```

### Docker
```bash
# Build and run container
docker build -t shopify-insights .
docker run -p 8000:8000 shopify-insights
```

### Railway
```bash
# Install Railway CLI
railway login
railway init
railway up
```

### Render
1. Connect your GitHub repository
2. Set build command: `pip install -r requirements.txt`
3. Set start command: `uvicorn app.main:app --host 0.0.0.0 --port $PORT`

## 🧪 Testing

Run the comprehensive test suite:

```bash
python test_submission.py
```

This will verify:
- Project structure integrity
- All imports and dependencies
- API endpoint functionality
- Error handling
- Store validation

## 🛠️ Tech Stack

| Technology | Purpose | Version |
|------------|---------|---------|
| **FastAPI** | Web framework | 0.116.1 |
| **Pydantic** | Data validation | 2.11.7 |
| **BeautifulSoup4** | Web scraping | 4.13.4 |
| **Requests** | HTTP client | 2.32.4 |
| **Uvicorn** | ASGI server | 0.35.0 |

## 🔧 Configuration

### Environment Variables (Optional)

| Variable | Description | Default |
|----------|-------------|---------|
| `PORT` | Server port | 8000 |
| `HOST` | Server host | 0.0.0.0 |

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## 📝 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🚨 Rate Limiting & Best Practices

- Be respectful of target websites
- Implement delays between requests when scraping multiple stores
- Consider implementing caching for frequently requested stores
- Monitor for rate limiting responses

## 🆘 Support

If you encounter any issues:

1. Check the [Issues](https://github.com/yourusername/shopify-insights-fetcher/issues) page
2. Run the test suite: `python test_submission.py`
3. Check the API documentation: `http://localhost:8000/docs`
4. Review the logs for error details

## 🎯 Example Usage

```python
import requests

# Test with a real Shopify store
response = requests.post(
    "http://your-api-url.com/fetch-insights",
    json={"website_url": "https://allbirds.com"}
)

insights = response.json()
print(f"Found {len(insights['product_catalog'])} products")
print(f"Social handles: {insights['social_handles']}")
```

---

**Made with ❤️ for the Shopify ecosystem**
