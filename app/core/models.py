from dataclasses import dataclass
from typing import List, Dict, Tuple

@dataclass
class Room:
    id: int
    room_type: str
    x: float        # center [0,1]
    y: float
    area: float
    metadata: Dict = None

@dataclass
class FloorPlanGraph:
    rooms: List[Room]
    edges: List[Tuple[int, int]]
