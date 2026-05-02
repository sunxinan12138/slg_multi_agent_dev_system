from app.agents.base import Agent
from app.core.models import AgentFinding

class IntegrationAgent(Agent):
    name = "联调辅助 Agent"

    def run(self, context: dict) -> list[AgentFinding]:
        modules = context.get("modules", [])

        checklist = [
            "确认服务端协议字段、客户端解析字段、默认值三方一致。",
            "确认新增枚举在 Java 后端、C#/Unity 客户端、配置表中均有覆盖。",
            "确认活动开始、结束、结算、领奖等时间边界。",
            "确认奖励发放具备幂等、防重复领取和审计日志。",
            "确认旧客户端或异常配置下的兜底展示。"
        ]

        if "Ranking" in modules:
            checklist.append("确认排行榜刷新频率、排序规则、同分 tie-break 和跨服/分服范围。")

        if "Alliance" in modules:
            checklist.append("确认联盟权限、成员变更、退出联盟后的活动归属和奖励资格。")

        if "Battle" in modules:
            checklist.append("确认战斗结算、战报回放、前后端随机种子或战斗结果一致性。")

        context["integration_checklist"] = checklist

        context["test_cases"] = [
            "正常流程：活动从预热到开启到结算到关闭，客户端状态正确展示。",
            "边界流程：活动结束瞬间请求领奖，服务端返回和客户端提示符合预期。",
            "异常流程：配置缺失或未知枚举，客户端有兜底文案，服务端有错误日志。",
            "幂等流程：重复点击领奖/弱网重试，不重复发奖。",
            "兼容流程：旧客户端收到新增字段或新增枚举不崩溃。"
        ]

        return [AgentFinding(
            agent=self.name,
            severity="info",
            title="已生成联调 checklist 和测试建议",
            detail=f"针对模块 {', '.join(modules) if modules else '通用玩法'} 生成联调项。",
            evidence=checklist[:5],
            suggestion="建议把 checklist 贴到飞书需求评论或 PR 描述中。"
        )]
