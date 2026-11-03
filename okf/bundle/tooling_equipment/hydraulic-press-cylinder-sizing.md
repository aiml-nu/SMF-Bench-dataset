---
type: Equation
title: hydraulic press cylinder sizing
description: Estimating piston diameter and hydraulic fluid volume for a press cylinder as a guideline only.
tags:
- hydraulic press
- cylinder sizing
- piston diameter
- hydraulic fluid
- accumulator
- press stroke
sources:
- id: R0489
  resource: /references/R0489.md
  title: Roll Forming Handbook
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Hydraulic press cylinder sizing is a method for estimating the piston diameter and the hydraulic fluid volume needed for a press cylinder. The method is intended as a guideline only. It ignores hydraulic losses, time delay and other components of the system.[^R0489]

# Key facts

### Piston diameter
- Piston diameter can be estimated from the required piston area; a 77.78 in² area corresponds to a diameter of about 10 in. (250 mm).[^R0489]
- The estimate ignores hydraulic losses, time delay and other components.[^R0489]

### Fluid volume
- A 10-in. diameter cylinder with a 1-in. working stroke displaces about 0.34 gal (1.23 l) of fluid per stroke.[^R0489]
- On the return stroke the rod volume is subtracted; with a 3-in. rod, one forward and return cycle needs about 0.643 gal (2.4 l) of hydraulic oil.[^R0489]

### Pump and accumulator
- Without an accumulator, the pump must supply the cylinder during the forward stroke only.[^R0489]
- An accumulator lets the pump run all the time and recharge during idle periods, so a smaller 14.5 gal/min pump can suffice.[^R0489]

### Stroke limits
- Practical punching strokes should be minimised; for example 0.160 in. (4 mm) for 0.060 in. (1.5 mm) material.[^R0489]
- Maximum cylinder stroke is usually about 4 to 6 in. (100 to 150 mm) to make punch and die changes easy.[^R0489]

# Equations
- $D = \sqrt{\frac{77.78 \times 4}{\pi}}$, where $D$ is the piston diameter in inches and 77.78 is the piston area in in²; the result is 9.95 in., approximately 10 in.[^R0489]

# Practical guidance
- Minimise practical punching strokes, for example 0.160 in. (4 mm) for 0.060 in. (1.5 mm) material.[^R0489]
- Keep maximum cylinder stroke near 4 to 6 in. (100 to 150 mm) so punch and die changes are easy.[^R0489]
- Consider an accumulator so that a smaller pump, such as 14.5 gal/min, can be used.[^R0489]

# Related concepts

- [hydraulic press](/tooling_equipment/hydraulic-press.md)
- [accumulator](/tooling_equipment/accumulator.md)

[^R0489]: Roll Forming Handbook (2005), p. 73
