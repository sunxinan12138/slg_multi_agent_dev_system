import httpx

class FeishuClient:
    def __init__(self, webhook_url: str | None = None):
        self.webhook_url = webhook_url

    def render_markdown(self, title: str, lines: list[str]) -> str:
        body = "\n".join(f"- {line}" for line in lines)
        return f"**{title}**\n{body}"

    async def send_text(self, text: str) -> bool:
        if not self.webhook_url:
            return False

        payload = {
            "msg_type": "text",
            "content": {
                "text": text
            }
        }

        async with httpx.AsyncClient(timeout=10) as client:
            r = await client.post(self.webhook_url, json=payload)
            return r.status_code < 300
