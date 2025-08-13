from pydantic import BaseModel, Field
from typing import List, Optional

class ClauseMatch(BaseModel):
    regulation_clause: str = Field(..., description="Clause from the regulation")
    matched_clause: str = Field("", description="Best matching clause from company docs (may be empty)")
    similarity: float = Field(..., ge=0.0, le=1.0, description="Cosine similarity 0..1")
    severity: str = Field(..., description="green|orange|red based on similarity bands")

class DriftCheckRequest(BaseModel):
    company_docs: List[str] = Field(..., description="List of company policy/document strings")
    regulation_text: Optional[str] = Field(None, description="Raw regulation text (optional if url is provided)")
    regulation_url: Optional[str] = Field(None, description="URL to scrape regulation content")

    # Optional tunables for caller control
    min_clause_len: int = Field(60, description="Min chars for a fragment to be treated as a clause")
    match_threshold: float = Field(0.50, description="Min similarity to consider a match (else drift)")

class DriftCheckResponse(BaseModel):
    summary: str
    results: List[ClauseMatch]
