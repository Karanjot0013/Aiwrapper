import os
from typing import List
from dotenv import load_dotenv
import google.generativeai as genai

load_dotenv()

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
GEMINI_MODEL = os.getenv("GEMINI_MODEL", "gemini-1.5-pro")

if not GEMINI_API_KEY:
    raise RuntimeError("GEMINI_API_KEY not set. Add it to your .env file.")

# Configure the Gemini SDK once
genai.configure(api_key=GEMINI_API_KEY)
_model = genai.GenerativeModel(GEMINI_MODEL)

def generate_summary(results: List[dict]) -> str:
    """
    Ask Gemini to produce a concise, actionable management summary.
    Input: list of dicts with keys: regulation_clause, matched_clause, similarity, severity.
    """
    # Create concise bullet lines to control tokens/cost
    lines = []
    for r in results:
        rc = r.get("regulation_clause", "")
        sev = r.get("severity", "?").upper()
        sim = r.get("similarity", 0.0)
        rc_short = (rc[:220] + "…") if len(rc) > 220 else rc
        lines.append(f"- [{sev} | {sim:.2f}] {rc_short}")

    prompt = (
        "You are a compliance analyst. Given the regulation-versus-policy comparisons below, "
        "write a short executive summary with:\n"
        "1) Overall risk level\n"
        "2) Top required actions (bulleted)\n"
        "3) Areas already compliant\n\n"
        "Comparisons:\n" + "\n".join(lines)
    )

    try:
        resp = _model.generate_content(
            prompt,
            generation_config={"temperature": 0.2}
        )
        return (resp.text or "").strip()
    except Exception as e:
        # Fail soft to keep API stable
        return f"Summary unavailable due to LLM error: {e}"
