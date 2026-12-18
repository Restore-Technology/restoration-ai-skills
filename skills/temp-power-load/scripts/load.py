#!/usr/bin/env python3
"""Plan drying-equipment power across a building's circuits.

Applies the 80% rule for continuous loads (drying equipment runs 24/7):
a circuit may carry at most 80% of its breaker rating, minus anything
already running on it. Largest loads are placed first, each on the usable
circuit with the most headroom left, so load is spread rather than stacked.

Usage:
    python load.py plan.json

plan.json:
{
  "equipment": [{"name": "LGR dehumidifier", "amps": 7.6, "qty": 2}, ...],
  "circuits":  [{"name": "Kitchen island 20A", "breaker_amps": 20,
                 "existing_amps": 0, "usable": true, "note": ""}, ...]
}
"""
import json
import sys

CONTINUOUS_FACTOR = 0.8


def plan(data: dict) -> dict:
    circuits = []
    for c in data["circuits"]:
        limit = c["breaker_amps"] * CONTINUOUS_FACTOR - c.get("existing_amps", 0.0)
        circuits.append({**c, "limit": round(limit, 2), "load": 0.0, "items": []})
    usable = [c for c in circuits if c.get("usable", True)]

    units = []
    for e in data["equipment"]:
        units += [(e["name"], float(e["amps"]))] * int(e.get("qty", 1))
    units.sort(key=lambda u: -u[1])

    unplaced = []
    for name, amps in units:
        fits = [c for c in usable if c["load"] + amps <= c["limit"] + 1e-9]
        if not fits:
            unplaced.append((name, amps))
            continue
        best = max(fits, key=lambda c: c["limit"] - c["load"])
        best["load"] = round(best["load"] + amps, 2)
        best["items"].append(name)

    return {
        "total_amps": round(sum(a for _, a in units), 2),
        "usable_capacity": round(sum(c["limit"] for c in usable), 2),
        "circuits": circuits,
        "unplaced": unplaced,
    }


def main() -> None:
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    with open(sys.argv[1]) as f:
        r = plan(json.load(f))
    print("| Circuit | Breaker | Limit (80% − existing) | Assigned | Load | Headroom |")
    print("|---|---|---|---|---|---|")
    for c in r["circuits"]:
        if not c.get("usable", True):
            print(f"| {c['name']} | {c['breaker_amps']}A | DO NOT USE | — | — | {c.get('note', '')} |")
            continue
        items = {}
        for i in c["items"]:
            items[i] = items.get(i, 0) + 1
        desc = ", ".join(f"{n} × {k}" for k, n in items.items()) or "—"
        print(f"| {c['name']} | {c['breaker_amps']}A | {c['limit']:.1f}A | {desc} | "
              f"{c['load']:.1f}A | {c['limit'] - c['load']:.1f}A |")
    print(f"\nTotal equipment draw: {r['total_amps']:.1f}A   Usable capacity: {r['usable_capacity']:.1f}A")
    if r["unplaced"]:
        print("UNPLACED (no circuit has room): " + ", ".join(f"{n} ({a}A)" for n, a in r["unplaced"]))
        sys.exit(2)
    print("All equipment placed.")


if __name__ == "__main__":
    main()
