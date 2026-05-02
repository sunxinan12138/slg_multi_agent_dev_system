from app.agents.base import Agent
from app.core.models import AgentFinding

REQUIRED_REWARD_FIELDS = {"id", "reward", "starttime", "endtime"}
STATE_FIELDS = {"state", "phase", "status"}

class ConfigConsistencyAgent(Agent):
    name = "配置一致性 Agent"

    def run(self, context: dict) -> list[AgentFinding]:
        configs = context.get("configs", {})
        findings = []

        for path, rows in configs.items():
            if isinstance(rows, list) and rows:
                fields = set(rows[0].keys())
                lower = {x.lower() for x in fields}

                if "reward" in lower:
                    missing = {f for f in REQUIRED_REWARD_FIELDS if f not in lower}
                    if missing:
                        findings.append(AgentFinding(
                            agent=self.name,
                            severity="high",
                            title="奖励配置字段可能不完整",
                            detail=f"{path} 包含 reward 字段，但缺少：{', '.join(sorted(missing))}。",
                            evidence=[path, str(sorted(fields))],
                            suggestion="奖励类配置建议包含 id、reward、startTime、endTime，并在服务端做时间窗口和幂等校验。"
                        ))

                if STATE_FIELDS & lower:
                    findings.append(AgentFinding(
                        agent=self.name,
                        severity="warn",
                        title="发现状态/阶段类配置",
                        detail=f"{path} 存在状态字段，需确认服务端枚举和 Unity 展示是否完全覆盖。",
                        evidence=[path],
                        suggestion="建议增加未知状态兜底展示，并在协议层保持枚举兼容。"
                    ))

        if not findings:
            findings.append(AgentFinding(
                agent=self.name,
                title="配置扫描完成",
                detail="未发现明显配置一致性风险。"
            ))

        return findings
