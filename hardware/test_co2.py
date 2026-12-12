"""Read ambient CO2 from an I2C SCD41 sensor."""
import time
import board
import adafruit_scd4x


def main() -> None:
    sensor = adafruit_scd4x.SCD4X(board.I2C())
    sensor.start_periodic_measurement()
    print("Waiting for a measurement. Press Ctrl+C to stop.")
    while True:
        time.sleep(5)
        if sensor.data_ready:
            print(f"CO2: {sensor.CO2} ppm | {sensor.temperature:.1f} C | {sensor.relative_humidity:.1f}%")


if __name__ == "__main__":
    main()
