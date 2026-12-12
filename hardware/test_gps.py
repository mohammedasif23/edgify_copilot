"""Read NMEA sentences from a UART-connected GPS receiver."""
import serial

PORT = "/dev/serial0"
BAUDRATE = 9600


def main() -> None:
    with serial.Serial(PORT, BAUDRATE, timeout=1) as gps:
        print(f"Listening on {PORT} at {BAUDRATE} baud. Press Ctrl+C to stop.")
        while True:
            line = gps.readline().decode("ascii", errors="replace").strip()
            if line:
                print(line)


if __name__ == "__main__":
    main()
