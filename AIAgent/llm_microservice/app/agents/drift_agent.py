from typing import List, Optional
from app.utils.text import ensure_text, split_into_clauses, classify_severity
from app.embeddings.vector_store import find_best_match
from app.regulations.scraper import scrape_regulation_text

def run_drift_detection(
    company_docs: List[str],
    regulation_text: Optional[str] = None,
    regulation_url: Optional[str] = None,
    min_clause_len: int = 60,
    match_threshold: float = 0.50,
):
    """
    Orchestrates Phase-1 flow:
      1) Get regulation text (prefer provided text; otherwise scrape URL)
      2) Normalize & split both sides into clauses
      3) For each regulation clause, find best company match via embeddings
      4) Map similarity → severity (green/orange/red)
      5) If below match_threshold, treat as unmapped (potential drift)
    Returns: List[dict] compatible with ClauseMatch
    """
    # 1) Get regulation text
    reg_text = (
        ensure_text(regulation_text)
        if regulation_text
        else scrape_regulation_text(regulation_url)
    )

    # 2) Combine company docs and normalize
    company_text = ensure_text("\n\n".join(company_docs))

    # 3) Split into clauses
    reg_clauses = split_into_clauses(reg_text, min_len=min_clause_len)
    company_clauses = split_into_clauses(company_text, min_len=min_clause_len)

    # 4) Match
    results = []
    for clause in reg_clauses:
        best_text, sim = find_best_match(clause, company_clauses)
        severity = classify_severity(sim)

        # 5) Apply threshold
        if sim < match_threshold:
            best_text = ""  # treat as missing coverage

        results.append({
            "regulation_clause": clause,
            "matched_clause": best_text,
            "similarity": round(float(sim), 4),
            "severity": severity,
        })

    return results
