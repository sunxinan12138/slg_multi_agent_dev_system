using UnityEngine;

public class AllianceActivityPanel : MonoBehaviour {
    public void RenderState(string state) {
        if (state == "OPEN") {
            Debug.Log("Activity Open");
        } else if (state == "CLOSED") {
            Debug.Log("Activity Closed");
        }

        // Missing PREPARE / SETTLEMENT fallback
    }
}
