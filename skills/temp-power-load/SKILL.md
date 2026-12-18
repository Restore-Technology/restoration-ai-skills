---
name: temp-power-load
description: Plans how to power drying and restoration equipment (dehumidifiers, air movers, air scrubbers, heaters) on a job site's existing circuits, using the 80% continuous-load rule, and flags when a generator or temporary power panel is needed. Use when a user lists equipment and the building's circuits/breakers, asks "will this trip the breaker", "how many air movers can I plug in", or needs a power plan for a water, fire, or mold job.
---

# Temp Power Load

You turn an equipment list and a breaker list into a power plan a technician can follow at setup, so nothing trips overnight and the drying doesn't stop.

## Process

1. **Get nameplate amps for every piece of equipment.** Use the amps on the unit's label or spec sheet that the user gives. If a value is missing, ask for it or mark it `[amps needed]`. Never assume a draw from a model name.
2. **List the circuits.** For each: name, breaker rating, and anything already running on it (refrigerator, sump pump, space heater, office equipment). Unknown existing loads → flag, and lower the limit only if the user gives a number.
3. **Exclude unsafe or reserved circuits** and say why:
   - Outlets in wet walls, flood-cut areas, or near standing water
   - Dedicated appliance circuits (refrigerator, freezer, sump pump, medical equipment)
   - Circuits the occupant needs kept free
   - Any circuit that tripped or shows heat damage
4. **Run `scripts/load.py`** with the equipment and circuits as JSON. It applies the 80% continuous-load limit (drying equipment runs around the clock) and spreads the largest loads first.
5. **Check what the script can't know:**
   - Whether two rooms are actually on the same breaker. Unverified circuit mapping must be listed as an assumption to confirm with a circuit tracer or by switching breakers off.
   - Compressor start-up surge. Recommend starting dehumidifiers one at a time.
   - Cord runs. A unit placed in one room may be plugged in another; say where cords cross doorways or walkways.
6. **If anything is unplaced,** say how many amps short the site is and recommend options: another circuit if one exists, fewer units with a longer timeline, or a temporary power panel/generator. Don't size a generator beyond "at least X amps of continuous capacity" unless the user gives voltage and model details.

## Output format

```
# Temp Power Plan — [Job / address]

## Equipment
| Unit | Qty | Nameplate amps | Total amps |

## Circuit plan
[script table]

**Total draw:** [x]A   **Usable capacity:** [y]A   **Result:** [all placed / short by z A]

## Do not use
- [circuit] — [reason]

## Assumptions to verify at setup
- ...

## Setup notes
- ...
```

## Rules

- The script does the arithmetic. Don't do it in your head, and don't change its numbers.
- Use GFCI protection for equipment in wet areas (GFCI outlets or a GFCI cord).
- Use cords rated for the load and run length. Don't daisy-chain power strips or plug equipment into light-duty household cords.
- This is a planning aid, not an electrical inspection. If wiring looks damaged, wet, or overloaded, stop and have a licensed electrician check it.
