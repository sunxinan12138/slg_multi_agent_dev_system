from app.agents.base import Agent
from app.core.models import AgentFinding

MODULE_KEYWORDS = {
    "联盟": "Alliance",
    "活动": "Activity",
    "战斗": "Battle",
    "行军": "March",
    "地图": "Map",
    "资源": "Resource",
    "奖励": "Reward",
    "排行榜": "Ranking",
    "城建": "CityBuild",
    "部队": "Troop",
    "科技": "Tech",
}

RISK_KEYWORDS = [
    "奖励", "重复领取", "时间", "阶段", "枚举", "排行榜", "跨天",
    "结算", "状态", "补偿", "权限", "联盟", "旧客户端"
]

class RequirementAgent(Agent):
    name = "需求理解 Agent"

    def run(self, context: dict) -> list[AgentFinding]:
        text = context.get("requirement_text", "")
        modules = []

        for cn, mod in MODULE_KEYWORDS.items():
            if cn in text or mod.lower() in text.lower():
                modules.append(mod)

        context["modules"] = sorted(set(modules))
        risks = [k for k in RISK_KEYWORDS if k in text]

        findings = []

        if modules:
            findings.append(AgentFinding(
                agent=self.name,
                severity="info",
                title="识别到需求影响模块",
                detail=f"需求可能影响模块：{', '.join(sorted(set(modules)))}。",
                evidence=[text[:500]],
                suggestion="建议后续按模块分别检查服务端逻辑、客户端表现、协议字段和配置表。"
            ))

        if risks:
            findings.append(AgentFinding(
                agent=self.name,
                severity="warn",
                title="识别到高风险玩法关键词",
                detail=f"需求包含这些高风险关键词：{', '.join(risks)}。",
                evidence=risks,
                suggestion="重点验证状态流转、时间边界、奖励幂等、排行榜刷新和客户端兜底展示。"
            ))

        if not findings:
            findings.append(AgentFinding(
                agent=self.name,
                title="需求已解析",
                detail="未发现明显高风险关键词。"
            ))

        return findings
