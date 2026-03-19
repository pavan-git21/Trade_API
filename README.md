# Trade Opportunities API

A FastAPI service that analyzes market data and provides trade opportunity insights for specific sectors in India.

# Project Structure

Trade/
    main.py            # FastAPI entry point
    routes.py          # API endpoints
    data_fetcher.py    # Market data collection
    ai_service.py      # OpenRouter AI logic
    report.py          # report generation
    security.py        # Authentication
    rate_limiter.py    # Rate limiting
    schemas.py         # Request/response models
    config.py          # API keys & settings
    requirements.txt   # Dependencies
    README.md          # This file


## Setup Instructions

# 1. Create Trade folder
cd trade_api

# 2. Install dependencies
pip install -r requirements.txt

# 3. Add your API key in config.py
OPENROUTER_API_KEY = "openrouter-api-key"

# 4. Run the server

uvicorn main:app --reload


# 5. Open API documentation

http://127.0.0.1:8000/docs


## Authentication

Every request must include a valid token in the header.

authorization: mysecrettoken

Without this token you will get a 401 Unauthorized error.


## API Endpoints

 Method | Endpoint | Description 
 GET  /home *Check if API is running* 
 GET  /analyze/{sector}  *Get market analysis for a sector* 
 GET  /test-rate-limit  *Test rate limiting* 

---

## Example Request
curl -X GET "http://127.0.0.1:8000/analyze/technology" \
     -H "authorization: mysecrettoken"


## Example Response

{
  "sector": "technology",
  "report": "# Market Analysis Report: Technology Sector\n## AI Analysis\n..."
}



## Example Sectors

- technology
- pharmaceuticals
- agriculture
- automobile
- finance


## Rate Limiting

- Maximum *5 requests per minute* per user
- After limit is exceeded you will get a *429 error*
- Counter resets after *60 seconds*



## Security Features

- Token based authentication
- Input validation on sector name
- Rate limiting 


## Tech Stack


FastAPI -> Web framework 
Uvicorn ->server
DuckDuckGo Search -> Live market data 
OpenRouter API -> AI analysis (Llama 3) 
Pydantic ->Data validation
HTTPX -> HTTP requests


## API Documentation

Interactive documentation available at:

http://127.0.0.1:8000/docs
