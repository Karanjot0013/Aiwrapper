from typing import Optional
import requests
from bs4 import BeautifulSoup
from app.utils.text import ensure_text

USER_AGENT = (
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
    "(KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
)

def scrape_regulation_text(url: Optional[str]) -> str:
    """
    Fetch HTML and extract readable text from common content areas.
    Phase-1: generic parser; Phase-2: per-site adapters for regulators.
    """
    if not url:
        return ""

    resp = requests.get(url, headers={"User-Agent": USER_AGENT}, timeout=20)
    resp.raise_for_status()

    soup = BeautifulSoup(resp.text, "html.parser")

    texts = []
    # Prefer article-ish containers if present
    for sel in ["article", "main", "section", "div[role='main']", "#content", ".content"]:
        node = soup.select_one(sel)
        if node:
            texts.append(node.get_text(" "))

    # Fallback to all paragraphs
    if not texts:
        paras = [p.get_text(" ") for p in soup.find_all("p")]
        texts.append("\n".join(paras))

    return ensure_text("\n".join(texts))
