"""Offline speech output via espeak-ng, with queued alerts added later."""
import subprocess


def speak(message: str) -> None:
    subprocess.run(["espeak-ng", message], check=False)
