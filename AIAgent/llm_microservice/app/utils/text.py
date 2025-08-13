import re
from typing import List

_WS_RE = re.compile(r"\s+")

def ensure_text(s: str) -> str:
    """Normalize whitespace to avoid noisy tokens."""
    return _WS_RE.sub(" ", (s or "").strip())

def split_into_clauses(text: str, min_len: int = 60) -> List[str]:
    """
    Split on newlines and sentence-like boundaries; keep only longer fragments.
    Heuristic: split on [newline] and sentence separators, then filter by length.
    """
    if not text:
        return []

    # normalize CRLF
    t = text.replace("\r", "")

    # split paragraphs, then sentences
    parts = []
    for para in t.split("\n"):
        segs = re.split(r"(?<=[.!?])\s+|;\s+", para)
        parts.extend(segs)

    cleaned = [ensure_text(p) for p in parts]
    return [c for c in cleaned if len(c) >= min_len]

def classify_severity(score: float) -> str:
    """
    Map similarity score to a traffic-light severity band.
    """
    if score >= 0.85:
        return "green"   # very likely covered
    if score >= 0.65:
        return "orange"  # partial coverage; review
    return "red"         # likely missing / materially different
