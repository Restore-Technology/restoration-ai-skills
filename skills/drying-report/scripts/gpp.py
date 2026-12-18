#!/usr/bin/env python3
"""Grains per pound (GPP) from temperature (°F) and relative humidity (%).

Usage:
    python gpp.py 72 45
    python gpp.py 72 45 --elevation 2500   # feet above sea level
"""
import argparse
import math


def pressure_hpa(elevation_ft: float = 0.0) -> float:
    """Standard atmospheric pressure at elevation (hPa)."""
    meters = elevation_ft * 0.3048
    return 1013.25 * (1 - 2.25577e-5 * meters) ** 5.25588


def gpp(temp_f: float, rh: float, elevation_ft: float = 0.0) -> float:
    tc = (temp_f - 32) * 5 / 9
    psat = 6.112 * math.exp(17.62 * tc / (243.12 + tc))
    pw = (rh / 100) * psat
    p = pressure_hpa(elevation_ft)
    return 7000 * 0.621945 * pw / (p - pw)


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("temp_f", type=float, help="dry-bulb temperature in °F")
    ap.add_argument("rh", type=float, help="relative humidity in %")
    ap.add_argument("--elevation", type=float, default=0.0, help="feet above sea level")
    a = ap.parse_args()
    print(f"{gpp(a.temp_f, a.rh, a.elevation):.1f}")


if __name__ == "__main__":
    main()
