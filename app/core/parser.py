import re
from typing import Dict
from .templates import TEMPLATES

def parse_requirements(text: str) -> Dict:
    text = text.lower()

    m = re.search(r'(\d+)\s*(bhk|bedroom)', text)
    bhk = int(m.group(1)) if m else 2

    m = re.search(r'(\d+)\s*(sqft|sq ft|square feet)', text)
    area = float(m.group(1)) if m else 1000

    orientation = None
    for d in ["north", "south", "east", "west"]:
        if d in text:
            orientation = d.upper()
            break

    return {"bhk": bhk, "area": area, "orientation": orientation}

def pick_template(req: Dict):
    bhk = req["bhk"]
    area = req["area"]

    candidates = [t for t in TEMPLATES if t["bhk"] == bhk]
    if not candidates:
        candidates = TEMPLATES

    best = min(candidates, key=lambda t: abs(t["area"] - area))
    return best["fn"](), best["area"]
