"""Export a trained YOLO checkpoint to NCNN for Raspberry Pi deployment."""
import argparse
from ultralytics import YOLO


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("weights", help="Path to a .pt checkpoint")
    args = parser.parse_args()
    print(YOLO(args.weights).export(format="ncnn", imgsz=640, half=False))


if __name__ == "__main__":
    main()
