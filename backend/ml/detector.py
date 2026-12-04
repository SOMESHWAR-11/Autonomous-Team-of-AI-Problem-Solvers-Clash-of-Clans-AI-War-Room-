from pathlib import Path
from ultralytics import YOLO

MODEL_PATH = Path(__file__).resolve().parent / "weights" / "yolov8n.pt"

class BuildingDetector:
    def __init__(self, model_path=MODEL_PATH):
        self.model_path = Path(model_path)
        self.model_path.parent.mkdir(parents=True, exist_ok=True)

        if self.model_path.exists():
            self.model = YOLO(str(self.model_path))
        else:
            self.model = YOLO("yolov8n.pt")
            self.model.save(str(self.model_path))

    def predict(self, image_path, confidence=0.25):
        results = self.model.predict(
            source=str(image_path),
            conf=confidence,
            verbose=False
        )

        detections = []

        for result in results:
            for box in result.boxes:
                class_id = int(box.cls[0])
                detections.append({
                    "class_id": class_id,
                    "class_name": self.model.names[class_id],
                    "confidence": round(float(box.conf[0]), 4),
                    "bbox": [
                        round(float(value), 2)
                        for value in box.xyxy[0].tolist()
                    ]
                })

        return detections
