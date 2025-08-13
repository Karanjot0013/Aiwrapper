from typing import List, Tuple
from sentence_transformers import SentenceTransformer, util

# A small, fast model that performs well for clause-level similarity
_model = SentenceTransformer("all-MiniLM-L6-v2")

def find_best_match(clause: str, company_clauses: List[str]) -> Tuple[str, float]:
    """
    Returns (best_text, best_score) for one regulation clause.
    If no candidates, returns ("", 0.0).
    """
    if not company_clauses:
        return "", 0.0

    clause_emb = _model.encode(clause, convert_to_tensor=True)
    comp_embs = _model.encode(company_clauses, convert_to_tensor=True)

    # Cosine similarity: higher is closer (already ~0..1)
    scores = util.pytorch_cos_sim(clause_emb, comp_embs)[0]
    best_idx = int(scores.argmax())
    best_score = float(scores[best_idx])

    return company_clauses[best_idx], best_score
