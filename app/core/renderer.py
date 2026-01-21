from PIL import Image, ImageDraw
import numpy as np

def render_plan(plan, size=512, path="vastu_plan.png"):
    img = Image.new("RGB", (size, size), "white")
    d = ImageDraw.Draw(img)

    for r in plan.rooms:
        side = np.sqrt(r.area) * 2
        cx, cy = r.x * size, r.y * size
        box = [cx-side/2, cy-side/2, cx+side/2, cy+side/2]
        d.rectangle(box, outline="black", width=2)
        d.text((cx-15, cy-8), r.room_type[:3], fill="black")

    for u, v in plan.edges:
        x1, y1 = plan.rooms[u].x * size, plan.rooms[u].y * size
        x2, y2 = plan.rooms[v].x * size, plan.rooms[v].y * size
        d.line([(x1,y1),(x2,y2)], fill="red", width=2)

    img.save(path)
    return path
