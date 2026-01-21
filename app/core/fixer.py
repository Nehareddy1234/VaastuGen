from .models import FloorPlanGraph

def _quadrant(x, y):
    if x >= 0.5 and y >= 0.5: return "SE"
    if x < 0.5 and y >= 0.5: return "SW"
    if x < 0.5 and y < 0.5: return "NW"
    return "NE"

def basic_vastu_fix(plan: FloorPlanGraph) -> FloorPlanGraph:
    for r in plan.rooms:
        q = _quadrant(r.x, r.y)

        if r.room_type == "kitchen" and q not in ["SE", "NW"]:
            r.x, r.y = 0.75, 0.75

        if "bath" in r.room_type and q == "NE":
            r.x, r.y = 0.25, 0.25

        if r.room_type == "master_bedroom" and q != "SW":
            r.x, r.y = 0.25, 0.75

    return plan
