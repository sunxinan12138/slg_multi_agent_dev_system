from pydantic import BaseModel, Field
from typing import Any, Optional

class AnalyzeRequest(BaseModel):
    repo_path: str = Field(..., description="本地 Git 仓库路径或示例目录")
    requirement_text: str = Field(..., description="飞书需求、策划说明或研发讨论文本")
    diff_text: Optional[str] = Field(default=None, description="PR/Git Diff 文本，可选")
    config_paths: list[str] = Field(default_factory=list, description="配置表路径，可选；为空时自动扫描 repo 下 csv/json")

class AgentFinding(BaseModel):
    agent: str
    severity: str = "info"
    title: str
    detail: str
    evidence: list[str] = Field(default_factory=list)
    suggestion: Optional[str] = None

class AnalyzeReport(BaseModel):
    project: str
    summary: str
    modules: list[str]
    findings: list[AgentFinding]
    integration_checklist: list[str]
    test_cases: list[str]
    feishu_message: str
    raw: dict[str, Any] = Field(default_factory=dict)
