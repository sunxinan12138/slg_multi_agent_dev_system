from fastapi import FastAPI
from app.core.models import AnalyzeRequest, AnalyzeReport
from app.core.orchestrator import Orchestrator

app = FastAPI(
    title="SLG 游戏研发多 Agent 协同开发系统",
    version="0.1.0"
)

orchestrator = Orchestrator()

@app.get("/health")
def health():
    return {
        "status": "ok",
        "service": "slg-multi-agent-dev-system"
    }

@app.post("/analyze", response_model=AnalyzeReport)
def analyze(req: AnalyzeRequest):
    return orchestrator.analyze(
        repo_path=req.repo_path,
        requirement_text=req.requirement_text,
        diff_text=req.diff_text,
        config_paths=req.config_paths,
    )
