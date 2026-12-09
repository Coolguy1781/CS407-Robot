import json
from pathlib import Path
import requests

NDJSON = Path("crazytaxi.ndjson")
OUT = Path("CrazyTaxiYOLO")
classes = {0: "human", 1: "bus", 2: "semi"}

OUT.mkdir(exist_ok=True)
session = requests.Session()

records = [json.loads(line) for line in NDJSON.read_text(encoding="utf-8").splitlines()]
images = [r for r in records if r.get("type") == "image"]

for i, record in enumerate(images, 1):
    split = record.get("split", "train")
    if split not in ("train", "val"):
        split = "train"
    image_dir = OUT / "images" / split
    label_dir = OUT / "labels" / split
    image_dir.mkdir(parents=True, exist_ok=True)
    label_dir.mkdir(parents=True, exist_ok=True)

    filename = record["file"]
    image_path = image_dir / filename
    if not image_path.exists():
        response = session.get(record["url"], timeout=60)
        response.raise_for_status()
        image_path.write_bytes(response.content)

    # NDJSON boxes are already normalized YOLO format: class, x_center, y_center, width, height
    boxes = record.get("annotations", {}).get("boxes", [])
    label_path = label_dir / (Path(filename).stem + ".txt")
    with label_path.open("w", encoding="utf-8") as f:
        for box in boxes:
            cls, x, y, w, h = box
            f.write(f"{int(cls)} {x} {y} {w} {h}\n")

    if i % 50 == 0 or i == len(images):
        print(f"Processed {i}/{len(images)}")

yaml_text = """path: .
train: images/train
val: images/val

names:
  0: human
  1: bus
  2: semi
"""
(OUT / "data.yaml").write_text(yaml_text, encoding="utf-8")
print(f"\nDone! Dataset created at: {OUT.resolve()}")
