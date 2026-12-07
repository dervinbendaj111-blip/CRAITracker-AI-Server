"""Optional YOLO detector adapter. Requires a trained Clash Royale card model."""
import os
from pathlib import Path

class CardDetector:
    def __init__(self):
        self.model = None
        self.error = None
        weights = os.getenv("MODEL_PATH", "models/clash_royale_cards.pt")
        if not Path(weights).exists():
            self.error = f"Model weights not found: {weights}"
            return
        try:
            from ultralytics import YOLO
            self.model = YOLO(weights)
        except Exception as exc:
            self.error = f"Could not load model: {type(exc).__name__}: {exc}"

    @property
    def ready(self):
        return self.model is not None

    def predict(self, image):
        if not self.ready:
            return []
        results = self.model.predict(image, conf=float(os.getenv("CONFIDENCE", "0.45")), imgsz=960, verbose=False)
        detections = []
        for result in results:
            names = result.names
            if result.boxes is None:
                continue
            for box in result.boxes:
                cls_id = int(box.cls[0].item())
                confidence = float(box.conf[0].item())
                xyxy = [round(float(v), 1) for v in box.xyxy[0].tolist()]
                detections.append({"card": str(names.get(cls_id, cls_id)), "confidence": round(confidence, 4), "box": xyxy})
        return detections
