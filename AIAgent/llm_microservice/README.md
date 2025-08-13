# Regulation Drift Detector — LLM Microservice (Phase 1)

Compares company policies with regulations (text or URL) at clause level, computes semantic similarity, maps to severity, and summarizes with **Gemini**.

## Run

```bash
python -m venv .venv
# mac/linux
source .venv/bin/activate
# windows
.\.venv\Scripts\activate

pip install -r requirements.txt

# set your Gemini key
echo "GEMINI_API_KEY=YOUR_KEY" > .env
# optional:
echo "GEMINI_MODEL=gemini-1.5-pro" >> .env

uvicorn app.main:app --reload --port 8000
