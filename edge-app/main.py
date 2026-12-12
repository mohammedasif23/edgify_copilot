"""Edgify Copilot main loop entry point."""
from config import MODEL_PATH
from vision_detector import VisionDetector


def main() -> None:
    detector = VisionDetector(MODEL_PATH)
    print(f"Edgify Copilot ready; model path: {detector.model_path}")
    print("Connect camera, GPS, IMU, and SCD41 integrations before road use.")


if __name__ == "__main__":
    main()
