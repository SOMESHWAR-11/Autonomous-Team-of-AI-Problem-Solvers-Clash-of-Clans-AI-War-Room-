from pathlib import Path
from tempfile import NamedTemporaryFile

from backend.ml.detector import BuildingDetector

_detector = None


def get_detector():
    global _detector

    if _detector is None:
        _detector = BuildingDetector()

    return _detector


def detect_objects(image_bytes, filename):
    suffix = Path(filename).suffix.lower()

    if suffix not in {".jpg", ".jpeg", ".png"}:
        raise ValueError("Only JPG, JPEG and PNG images are supported.")

    with NamedTemporaryFile(suffix=suffix, delete=False) as temp:
        temp.write(image_bytes)
        temp_path = Path(temp.name)

    try:
        detector = get_detector()
        detections = detector.predict(temp_path)

        return {
            "filename": filename,
            "detection_count": len(detections),
            "detections": detections
        }
    finally:
        temp_path.unlink(missing_ok=True)
