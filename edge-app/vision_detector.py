"""Camera and model integration boundary for the edge runtime."""
from pathlib import Path


class VisionDetector:
    def __init__(self, model_path: str) -> None:
        self.model_path = Path(model_path)

    def detect(self, frame):
        """Return normalized hazard detections for one camera frame."""
        # Integrate the exported NCNN runtime here after model validation.
        return []
