"""Cabin air-quality alert policy."""


def needs_ventilation(co2_ppm: int, threshold_ppm: int) -> bool:
    return co2_ppm >= threshold_ppm
