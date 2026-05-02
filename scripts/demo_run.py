import json
from app.core.orchestrator import Orchestrator

if __name__ == "__main__":
    requirement = "联盟活动新增预热阶段，增加奖励领取窗口和排行榜展示，客户端需要展示新状态。"
    diff = "enum AllianceActivityState { PREPARE, OPEN, SETTLEMENT, CLOSED } // reward time state proto rank"

    report = Orchestrator().analyze(
        repo_path="examples/slg_repo",
        requirement_text=requirement,
        diff_text=diff
    )

    print(json.dumps(report.model_dump(), ensure_ascii=False, indent=2))
