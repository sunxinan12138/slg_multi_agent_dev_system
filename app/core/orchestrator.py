from app.agents.requirement_agent import RequirementAgent
from app.agents.code_agent import CodeUnderstandingAgent
from app.agents.config_agent import ConfigConsistencyAgent
from app.agents.pr_review_agent import PRReviewAgent
from app.agents.integration_agent import IntegrationAgent
from app.core.models import AnalyzeReport
from app.integrations.git_scanner import GitScanner
from app.integrations.config_loader import ConfigLoader
from app.integrations.feishu import FeishuClient
from app.core.config import settings

class Orchestrator:
    def __init__(self):
        self.agents = [
            RequirementAgent(),
            CodeUnderstandingAgent(),
            ConfigConsistencyAgent(),
            PRReviewAgent(),
            IntegrationAgent(),
        ]

    def analyze(self, repo_path: str, requirement_text: str, diff_text: str = None, config_paths: list[str] = None) -> AnalyzeReport:
        scanner = GitScanner(max_files=settings.max_scan_files)
        loader = ConfigLoader()

        context = {
            "repo_path": repo_path,
            "requirement_text": requirement_text,
            "diff_text": diff_text or "",
            "code_files": scanner.scan(repo_path),
            "configs": loader.auto_load(repo_path, config_paths or []),
        }

        findings = []
        for agent in self.agents:
            findings.extend(agent.run(context))

        high = [f for f in findings if f.severity == "high"]
        warn = [f for f in findings if f.severity == "warn"]

        summary = f"分析完成：发现 {len(high)} 个高风险项、{len(warn)} 个警告项、共 {len(findings)} 条 Agent 结论。"

        feishu = FeishuClient().render_markdown(
            "SLG 多 Agent 研发分析报告",
            [summary] + [f"[{f.severity}] {f.title}：{f.detail}" for f in findings[:20]]
        )

        return AnalyzeReport(
            project=repo_path,
            summary=summary,
            modules=context.get("modules", []),
            findings=findings,
            integration_checklist=context.get("integration_checklist", []),
            test_cases=context.get("test_cases", []),
            feishu_message=feishu,
            raw={
                "code_file_count": len(context.get("code_files", [])),
                "config_count": len(context.get("configs", {})),
                "code_index": context.get("code_index", {}),
            }
        )
