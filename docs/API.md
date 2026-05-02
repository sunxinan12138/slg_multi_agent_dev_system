# API

## GET /health

返回服务状态。

## POST /analyze

请求字段：

- repo_path：本地 Git 仓库路径或示例目录。
- requirement_text：飞书需求、策划说明或研发讨论文本。
- diff_text：PR 或 Git Diff 文本，可选。
- config_paths：配置表路径，可选；为空时自动扫描 repo 下 csv/json。

请求示例：

    {
      "repo_path": "examples/slg_repo",
      "requirement_text": "联盟活动新增预热阶段，增加奖励领取窗口和排行榜展示，客户端需要展示新状态。",
      "diff_text": "enum AllianceActivityState { PREPARE, OPEN, SETTLEMENT, CLOSED }",
      "config_paths": []
    }

返回 AnalyzeReport，包含 summary、modules、findings、integration_checklist、test_cases、feishu_message。
