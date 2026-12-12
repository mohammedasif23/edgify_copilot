"""Project a conservative forward driving corridor from vehicle yaw."""


def is_in_corridor(detection: dict, yaw_degrees: float, frame_width: int) -> bool:
    """Placeholder corridor gate; calibrate with camera intrinsics and steering input."""
    center_x = detection.get("center_x", frame_width / 2)
    return abs(center_x - frame_width / 2) < frame_width * 0.3
