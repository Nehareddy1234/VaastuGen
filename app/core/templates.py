from .models import Room, FloorPlanGraph

def template_2bhk_800sqft() -> FloorPlanGraph:
    rooms = [
        Room(0, "living", 0.5, 0.3, 180),
        Room(1, "kitchen", 0.8, 0.7, 90),
        Room(2, "bedroom", 0.2, 0.7, 130),
        Room(3, "bedroom", 0.6, 0.8, 130),
        Room(4, "bathroom", 0.2, 0.3, 50),
    ]
    edges = [(0,1), (0,2), (0,3), (2,4)]
    return FloorPlanGraph(rooms, edges)

def template_3bhk_1200sqft() -> FloorPlanGraph:
    rooms = [
        Room(0, "living", 0.5, 0.25, 220),
        Room(1, "kitchen", 0.8, 0.7, 100),
        Room(2, "master_bedroom", 0.25, 0.75, 160),
        Room(3, "bedroom", 0.65, 0.85, 140),
        Room(4, "bathroom", 0.25, 0.4, 60),
    ]
    edges = [(0,1), (0,2), (0,3), (2,4)]
    return FloorPlanGraph(rooms, edges)

TEMPLATES = [
    {"bhk": 2, "area": 800, "fn": template_2bhk_800sqft},
    {"bhk": 3, "area": 1200, "fn": template_3bhk_1200sqft},
]
