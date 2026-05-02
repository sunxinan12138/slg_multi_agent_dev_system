# SLG 游戏研发多 Agent 协同开发系统

这是一个面向 SLG 游戏研发的多 Agent 协同开发系统 MVP，覆盖 Java 后端、C#/Unity 客户端、策划配置表、Git Diff 与飞书协作输出场景。

核心能力：

- 需求理解 Agent：解析需求文本，识别 SLG 玩法模块和风险关键词。
- 代码理解 Agent：扫描 Java / C# / Unity / Proto / CSV / JSON 文件，定位相关模块代码。
- 配置一致性 Agent：检查配置表中状态、奖励、时间窗口等常见风险。
- PR Review Agent：扫描 Diff，识别 enum、reward、time、proto、state、rank 等高风险变更。
- 联调辅助 Agent：生成前后端联调 checklist 与测试用例建议。
- 飞书协同适配：把报告渲染成适合发送到飞书的 Markdown 文本。

快速开始：

    cd slg_multi_agent_dev_system
    python -m venv .venv
    source .venv/bin/activate
    pip install -r requirements.txt
    uvicorn app.main:app --reload --port 8000

Windows 激活虚拟环境：

    .venv\Scripts\activate

打开 API 文档：

    http://127.0.0.1:8000/docs

运行本地 Demo：

    python scripts/demo_run.py

API 示例：

    curl -X POST http://127.0.0.1:8000/analyze \
      -H "Content-Type: application/json" \
      -d '{"repo_path":"examples/slg_repo","requirement_text":"联盟活动新增预热阶段，增加奖励领取窗口和排行榜展示，客户端需要展示新状态。","diff_text":"enum AllianceActivityState { PREPARE, OPEN, SETTLEMENT, CLOSED } // reward time state proto rank","config_paths":[]}'

目录说明：

app/agents             多 Agent 实现
app/core               编排器、配置、数据模型
app/integrations       Git 扫描、配置加载、飞书适配
app/llm                LLM 抽象与 Mock 实现
examples/slg_repo      示例 SLG 代码仓库
scripts/demo_run.py    本地演示脚本
tests                  单元测试

生产落地建议：

- 接入真实 Git 平台，例如 GitLab、GitHub Enterprise、Gitea。
- 接入飞书开放平台或机器人 webhook。
- 接入企业内部大模型网关。
- 增加向量检索、代码权限控制、CI/CD Review Gate。
- 将 Agent 报告写回 PR 评论、飞书文档或研发知识库。
