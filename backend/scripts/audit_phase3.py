from pathlib import Path
import yaml
from PIL import Image

ROOT = Path("backend/ml")
DATASET = ROOT / "dataset"
CLASSES = DATASET / "classes.txt"

print("\n========== PHASE 3 AUTOMATED AUDIT ==========\n")

# 1. Check class configuration
if not CLASSES.exists():
    print("ERROR: classes.txt missing")
    raise SystemExit(1)

classes = [x.strip() for x in CLASSES.read_text().splitlines() if x.strip()]
print("Classes:", len(classes))

# 2. Check dataset splits
total_images = 0
total_labels = 0

for split in ["train", "val", "test"]:
    image_dir = DATASET / "images" / split
    label_dir = DATASET / "labels" / split

    images = list(image_dir.glob("*")) if image_dir.exists() else []
    images = [p for p in images if p.suffix.lower() in [".jpg", ".jpeg", ".png"]]
    labels = list(label_dir.glob("*.txt")) if label_dir.exists() else []

    total_images += len(images)
    total_labels += len(labels)

    print(f"{split}: {len(images)} images | {len(labels)} labels")

# 3. Check external Roboflow dataset separately
external = ROOT / "external_sources" / "roboflow_coc_v1"
print("\nRoboflow folder exists:", external.exists())

# 4. Check YAML
yaml_path = DATASET / "data.yaml"
if yaml_path.exists():
    config = yaml.safe_load(yaml_path.read_text())
    print("YAML classes:", config.get("nc"))
    print("YAML names:", len(config.get("names", {})))
else:
    print("ERROR: data.yaml missing")

print("\n========== RESULT ==========")
print("Total training images:", total_images)
print("Total label files:", total_labels)

if total_images == 0:
    print("STATUS: DATA COLLECTION PENDING")
elif total_images != total_labels:
    print("STATUS: IMAGE-LABEL COUNT MISMATCH")
else:
    print("STATUS: STRUCTURAL CHECK PASSED")
    print("Note: Annotation accuracy still requires visual review.")
