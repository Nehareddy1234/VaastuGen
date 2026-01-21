from typing import Dict
from .models import FloorPlanGraph

def _quadrant(x, y):
    if x >= 0.5 and y >= 0.5: return "SE"
    if x < 0.5 and y >= 0.5: return "SW"
    if x < 0.5 and y < 0.5: return "NW"
    return "NE"

def evaluate_vastu(plan: FloorPlanGraph) -> Dict:
    score = 100
    violations = []

    for r in plan.rooms:
        q = _quadrant(r.x, r.y)

        if r.room_type == "kitchen" and q not in ["SE", "NW"]:
            score -= 15
            violations.append("kitchen_not_SE_or_NW")

        if "bath" in r.room_type and q == "NE":
            score -= 20
            violations.append("bathroom_in_NE")

        if r.room_type == "master_bedroom" and q != "SW":
            score -= 10
            violations.append("master_not_SW")

    return {"score": max(score, 0), "violations": violations}
