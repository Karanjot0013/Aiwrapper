from fastapi import APIRouter, HTTPException
from app.models.schema import DriftCheckRequest, DriftCheckResponse
from app.agents.drift_agent import run_drift_detection
from app.agents.response_generator import generate_summary

router = APIRouter()

@router.post("/drift-check", response_model=DriftCheckResponse)
async def drift_check(payload: DriftCheckRequest):
    """
    Accepts company policy docs and either regulation_text or regulation_url.
    Returns clause-level similarity and a Gemini-generated summary.
    """
    if not payload.company_docs:
        raise HTTPException(status_code=400, detail="company_docs cannot be empty")
    if not payload.regulation_text and not payload.regulation_url:
        raise HTTPException(status_code=400, detail="Provide regulation_text or regulation_url")

    results = run_drift_detection(
        company_docs=payload.company_docs,
        regulation_text=payload.regulation_text,
        regulation_url=payload.regulation_url,
        min_clause_len=payload.min_clause_len,
        match_threshold=payload.match_threshold,
    )

    summary = generate_summary(results)
    return DriftCheckResponse(summary=summary, results=results)
