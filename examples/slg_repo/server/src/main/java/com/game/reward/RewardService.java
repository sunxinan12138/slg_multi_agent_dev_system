package com.game.reward;

public class RewardService {
    public void grantReward(long playerId, String reward) {
        // TODO: idempotent grant reward
        System.out.println("grant reward " + reward + " to " + playerId);
    }
}
