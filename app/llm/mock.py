from app.llm.base import LLMClient

class MockLLMClient(LLMClient):
    def complete(self, system: str, prompt: str) -> str:
        return (
            "MockLLM: 已完成结构化分析。"
            "建议关注协议字段、状态枚举、配置边界、奖励幂等和客户端展示覆盖。"
        )
