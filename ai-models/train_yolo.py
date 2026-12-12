"""Train the road-hazard YOLO model; provide your dataset YAML at runtime."""
import argparse
from ultralytics import YOLO


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--data", required=True, help="YOLO dataset YAML")
    parser.add_argument("--model", default="yolo11n.pt")
    parser.add_argument("--epochs", type=int, default=100)
    args = parser.parse_args()
    YOLO(args.model).train(data=args.data, epochs=args.epochs, imgsz=640)


if __name__ == "__main__":
    main()
