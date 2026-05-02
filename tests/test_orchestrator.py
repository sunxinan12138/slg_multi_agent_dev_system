from app.core.orchestrator import Orchestrator

def test_demo_report():
    report = Orchestrator().analyze(
        "examples/slg_repo",
        "联盟活动新增预热阶段，增加奖励领取窗口和排行榜展示，客户端需要展示新状态。",
        "enum AllianceActivityState { PREPARE, OPEN, SETTLEMENT, CLOSED } // reward time state proto rank"
    )

    assert report.findings
    assert "Alliance" in report.modules
    assert "Activity" in report.modules
    assert report.integration_checklist
    assert report.test_cases
    assert report.raw["code_file_count"] > 0
