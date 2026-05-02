package com.game.alliance;

public class AllianceActivityService {
    public enum AllianceActivityState {
        PREPARE,
        OPEN,
        SETTLEMENT,
        CLOSED
    }

    public boolean claimReward(long playerId, int activityId) {
        // TODO: check repeated claim and activity time window
        return true;
    }

    public void settleRanking(int activityId) {
        // TODO: ranking settlement logic
    }
}
