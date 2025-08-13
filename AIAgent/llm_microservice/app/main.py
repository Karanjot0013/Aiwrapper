from fastapi import FastAPI
from app.api.routes import router

app = FastAPI(title="Regulation Drift Detector — LLM Microservice")

# Mount API routes underneath /api
app.include_router(router, prefix="/api")

# Simple health checks (useful for uptime probes / orchestration)
@app.get("/")
def root():
    return {"ok": True, "service": "llm_microservice"}

@app.get("/health")
def health():
    return {"status": "healthy"}
