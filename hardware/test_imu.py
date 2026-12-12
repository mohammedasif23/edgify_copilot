"""Minimal I2C presence check for the selected IMU."""
from smbus2 import SMBus


def main() -> None:
    with SMBus(1) as bus:
        found = [hex(addr) for addr in range(0x03, 0x78) if bus.write_quick(addr) is None]
    print("I2C devices:", ", ".join(found) or "none")


if __name__ == "__main__":
    main()
