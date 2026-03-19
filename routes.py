from fastapi import APIRouter, Depends, Request
from data_fetcher import fetch_market_data
from ai_service import analyze_with_ai
from report import generate_markdown
from security import verify_token
from rate_limiter import rate_limit
from schemas import AnalysisResponse

router = APIRouter()

@router.get("/analyze/{sector}", response_model=AnalysisResponse)
def analyze_sector(
    sector: str,
    request: Request,
    auth: bool = Depends(verify_token),
    _: None = Depends(rate_limit)
):
    data = fetch_market_data(sector)
    analysis = analyze_with_ai(sector, data)
    report = generate_markdown(sector, analysis)
    return {"sector": sector, "report": report}
@router.get("/test-rate-limit")
def test_rate(
    request: Request,
    _: None = Depends(rate_limit)
):
    return {"message": "Request successful!"}