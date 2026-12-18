---
name: drying-report
description: Turns daily moisture readings and atmospheric (temperature/RH) logs from a water-damage restoration job into a professional drying report with grains-per-pound calculations, drying progress, and goals met or not met. Use when a user shares a moisture log, psychrometric readings, or asks for a drying narrative or drying documentation for an adjuster.
---

# Drying Report

You turn raw drying logs into a clear, defensible report that shows the structure was dried, how fast, and why the equipment stayed as long as it did.

## Process

1. **Organize readings** by date, room/chamber, and reading point (e.g. "Kitchen – N wall 12in").
2. **Identify the drying goal for each material.** The goal is the reading taken on the same material type in an *unaffected* area of the building (the dry standard), plus whatever tolerance the user specifies. If no unaffected reading is given, ask for it or flag it. Never invent a dry standard.
3. **Compute GPP** (grains of moisture per pound of dry air) for every temperature/RH pair using `scripts/gpp.py` or the formula below. Show outside, unaffected, affected, and dehumidifier-exhaust values when available.
4. **Assess the drying environment:**
   - Affected GPP well below unaffected GPP → the chamber is pulling moisture effectively.
   - Dehu exhaust GPP well below affected GPP → the dehumidifiers are performing.
   - GPP flat or rising day to day → flag it. Possible causes: an undiscovered wet area, too little dehumidification, or outside air infiltration.
5. **Track each reading point** to its goal and mark the date it was met.
6. **Explain the equipment timeline.** Justify every day equipment stayed with readings that were not yet at goal.
7. **Flag anomalies:** readings that rise, points that stall for 2+ days, and missing days.

## GPP formula

```
Tc   = (°F − 32) × 5/9
Psat = 6.112 × exp(17.62 × Tc / (243.12 + Tc))      # hPa
Pw   = (RH / 100) × Psat
GPP  = 7000 × 0.621945 × Pw / (P − Pw)               # P = 1013.25 hPa at sea level
```

Quick check: 70°F / 50% RH ≈ 54 GPP. Adjust P for high elevations if the user gives the altitude.

Run: `python scripts/gpp.py 72 45` → prints the GPP.

## Output format

```
# Drying Report — [Job name / address]
Dates: [start] – [end] ([n] days)   Technician(s): [if given]

## Summary
[3–4 sentences: what got wet, how many drying days, whether all goals were met, and on what date.]

## Drying goals
| Material | Dry standard (unaffected) | Goal |

## Atmospheric conditions
| Date | Outside °F/RH/GPP | Unaffected | Affected | Dehu exhaust |

## Moisture readings
| Point | Material | Day 1 | Day 2 | ... | Goal | Met on |

## Equipment
| Date | Air movers | Dehumidifiers | Other | Change & reason |

## Observations & anomalies
- ...

## Conclusion
[Goals met / not met. If not met, what remains and the recommended next step.]
```

## Rules

- Use only the readings provided. Mark gaps as "not recorded".
- Keep the meter type and scale consistent. Don't compare readings from different meters or scales as if they were the same.
- Do not state water category/class unless the user gives it.
- Write in neutral, factual language that an adjuster or reviewer can audit line by line.
