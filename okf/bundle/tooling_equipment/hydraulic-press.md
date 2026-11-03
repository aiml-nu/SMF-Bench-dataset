---
type: Equipment
title: hydraulic press
description: A press that uses a hydraulic pump and cylinders to drive a ram, offering high, controllable force for forming, bending, punching and cutting.
tags:
- press
- hydraulic
- ram
- energy
- standby power
- forming
sources:
- id: R0328
  resource: /references/R0328.md
  title: 'TO 34-1-10 Technical Manual: Machining Equipment and Fundamentals'
- id: R0489
  resource: /references/R0489.md
  title: Roll Forming Handbook
- id: R0542
  resource: /references/R0542.md
  title: An Environmental and Cost Analysis of Stamping Sheet Metal Parts
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
A hydraulic press generates force from pressurised hydraulic fluid driving a ram via a pump and cylinders [^R0328]. It provides much more power than mechanical presses and is used for forming, bending, punching and cutting thicker material [^R0328][^R0489]. A small C-frame hydraulic notching variant is used for punching and notching in roll forming lines, with cylinder-driven stroke and die transfer [^R0489].

# Key facts

### Control and applications
- Ram velocity and load are decoupled, which aids control; this makes hydraulic presses suitable for prototyping and low volume production, though they are slower than mechanical presses [^R0542].
- Pressure, stroke length and speed are adjustable to control forming precision [^R0328].

### Energy use
- An 800 short ton hydraulic press used for 1 mm aluminum truck hoods averaged 1.2 kWh per part over a 170 s cycle, with a standby power of 19 kW [^R0542].
- Standby power is high because fixed-speed motors circulate hydraulic fluid during idling [^R0542].
- The power factor was about 0.5 during most of forming, causing high reactive current and line and transformer losses [^R0542].
- Reducing the forming load from 750 to 500 ton lowered the power peak only from 120 kW to 100 kW, a negligible difference to cumulative energy; energy per stroke is therefore an appropriate normalization for hydraulic presses [^R0542].

### Cycle and die data
- A small hydraulic C-frame notching press can run at 50 strokes per minute, with material or flying die transfer taking about 0.75 s per cycle [^R0489].
- Press data needed for die design include shut height, press head adjustability, die clearance between posts, and pass line height and adjustability; these must be specified when purchasing [^R0489].

# Practical guidance
- Dies should be made to fit the press accurately; past mistakes should not be corrected by moving the press or adjusting die shut height but by reworking the dies [^R0489].
- Motor speed control with DC motors or adjustable-speed drives can save standby energy [^R0542].

# Related concepts

- [hydroforming press](/tooling_equipment/hydroforming-press.md)
- [arbor press](/tooling_equipment/arbor-press.md)
- [hydraulic press cylinder sizing](/tooling_equipment/hydraulic-press-cylinder-sizing.md)
- [accumulator](/tooling_equipment/accumulator.md)
- [die accelerator](/tooling_equipment/die-accelerator.md)
- [press energy consumption](/economics_sustainability/press-energy-consumption.md)
- [power factor](/economics_sustainability/power-factor.md)
- [standby power](/economics_sustainability/standby-power.md)

[^R0328]: TO 34-1-10 Technical Manual: Machining Equipment and Fundamentals (2025), p. 264, 268
[^R0489]: Roll Forming Handbook (2005), p. 73, 74, 75
[^R0542]: An Environmental and Cost Analysis of Stamping Sheet Metal Parts (2017), p. 3, 4, 10
