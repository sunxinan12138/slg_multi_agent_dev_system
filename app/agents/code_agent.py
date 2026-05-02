from collections import defaultdict
from app.agents.base import Agent
from app.core.models import AgentFinding

class CodeUnderstandingAgent(Agent):
    name = "代码理解 Agent"

    def run(self, context: dict) -> list[AgentFinding]:
        files = context.get("code_files", [])
        modules = context.get("modules", [])
        index = defaultdict(list)

        for f in files:
            text_low = f.text.lower()
            path_low = f.path.lower()
            for m in modules:
                if m.lower() in text_low or m.lower() in path_low:
                    index[m].append(f.path)

        context["code_index"] = dict(index)
        findings = []

        for m, paths in index.items():
            findings.append(AgentFinding(
                agent=self.name,
                severity="info",
                title=f"定位到 {m} 相关代码",
                detail=f"共定位到 {len(paths)} 个相关文件。",
                evidence=paths[:10],
                suggestion="建议结合 Git Diff 检查协议、枚举、状态机和客户端 UI 逻辑是否同步修改。"
            ))

        if not findings:
            findings.append(AgentFinding(
                agent=self.name,
                severity="warn",
                title="未定位到明显相关代码",
                detail="可能是模块命名与需求描述不一致，建议补充英文模块名或更具体的类名。"
            ))

        return findings
