from app.agents.base import Agent
from app.core.models import AgentFinding

PATTERNS = {
    "enum": ("warn", "枚举变更", "枚举变更需要检查客户端展示、协议兼容和默认兜底。"),
    "reward": ("high", "奖励逻辑变更", "奖励逻辑需要检查重复领取、补发、事务、幂等和日志。"),
    "time": ("warn", "时间逻辑变更", "时间逻辑需要检查时区、跨天、活动边界和配置窗口。"),
    "proto": ("warn", "协议变更", "协议变更需要检查前后端字段同步、可选字段和旧客户端兼容。"),
    "state": ("warn", "状态流转变更", "状态流转需要检查非法状态、回滚、重入和客户端表现。"),
    "rank": ("warn", "排行榜逻辑变更", "排行榜逻辑需要检查刷新频率、排序规则、同分处理和结算时机。"),
}

class PRReviewAgent(Agent):
    name = "PR Review Agent"

    def run(self, context: dict) -> list[AgentFinding]:
        diff = (context.get("diff_text") or "").lower()
        findings = []

        if not diff.strip():
            return [AgentFinding(
                agent=self.name,
                title="未提供 Diff",
                detail="跳过 PR Diff 风险扫描。"
            )]

        for key, (sev, title, suggestion) in PATTERNS.items():
            if key in diff:
                findings.append(AgentFinding(
                    agent=self.name,
                    severity=sev,
                    title=title,
                    detail=f"Diff 中出现关键词 `{key}`，可能涉及 {title}。",
                    evidence=[key],
                    suggestion=suggestion
                ))

        if not findings:
            findings.append(AgentFinding(
                agent=self.name,
                title="Diff 扫描完成",
                detail="未发现内置规则命中的明显风险。"
            ))

        return findings
