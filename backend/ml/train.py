from pathlib import Path
from ultralytics import YOLO

ROOT = Path(__file__).resolve().parent
DATASET_YAML = ROOT / "dataset" / "data.yaml"
TRAIN_IMAGES = ROOT / "dataset" / "images" / "train"
VAL_IMAGES = ROOT / "dataset" / "images" / "val"
WEIGHTS = ROOT / "weights" / "yolov8n.pt"


def count_images(folder):
    extensions = {".jpg", ".jpeg", ".png"}
    return sum(
        1 for file in folder.iterdir()
        if file.is_file() and file.suffix.lower() in extensions
    )


def main():
    if not DATASET_YAML.exists():
        raise FileNotFoundError(f"Dataset config missing: {DATASET_YAML}")

    if not WEIGHTS.exists():
        raise FileNotFoundError(f"Model weights missing: {WEIGHTS}")

    train_count = count_images(TRAIN_IMAGES)
    val_count = count_images(VAL_IMAGES)

    print("Training images:", train_count)
    print("Validation images:", val_count)

    if train_count == 0 or val_count == 0:
        raise RuntimeError(
            "Training stopped: add labeled images to train and val first."
        )

    model = YOLO(str(WEIGHTS))

    model.train(
        data=str(DATASET_YAML),
        epochs=100,
        imgsz=640,
        batch=4,
        device="cpu",
        project=str(ROOT / "runs"),
        name="coc_building_detector"
    )


if __name__ == "__main__":
    main()
