---
type: Equipment
title: die accelerator
description: A mechanism that accelerates a flying die from its home position up to strip speed, synchronised with the product so the cut is made while the strip is moving.
tags:
- die accelerator
- flying die
- sheet metal
- press tooling
- strip speed
- synchronisation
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
A die accelerator brings a flying die from its home position up to strip speed so that the tool engages the moving product at the press centre. The die is synchronised with the product so the cut is made on the move. After the cut the die decelerates and returns home. Several accelerator types exist, differing in cost and tolerance.

# Key facts

### Operation
- For best performance the flying die should travel at strip speed when the tool engages at the press centre, then decelerate and return home after the cut [^R0489]
- Kick-out acceleration before the product hits the stop can raise buckling-limited forming speed by 100 to 200% [^R0489]

### Accelerator types and performance
- Pneumatic accelerators are inexpensive but relatively inaccurate, because acceleration is nonlinear and affected by friction and air pressure fluctuation; speed is often set by eye [^R0489]
- Air cylinder accelerators achieve ±0.25 in. (±6 mm) tolerance for product running at about 120 to 180 ft/min (36 to 55 m/min) [^R0489]
- Air-over-oil accelerators use hydraulic flow control to make die travel more uniform and give better tolerance than pneumatic cylinders [^R0489]
- Rack and pinion accelerators driven by DC motors with closed-loop encoders are the most versatile; a 16,000 lb (71 kN) die can be accelerated to 60 ft/min (18 m/min) every 6 s [^R0489]
- Cam accelerators are inexpensive and suitable for smaller dies; a well designed cam achieves ±0.030 in. (0.75 mm) tolerance at medium speed [^R0489]
- Gradual cam profiles reduce impact and accelerating force [^R0489]
- Positive stop accelerators give good tolerance at low cost, since the stop is at a fixed distance from the die [^R0489]

# Equations
- Required air cylinder bore diameter (inches for p in psi, F in lb): $D \cong 1.13\sqrt{\frac{F}{p}}$, where $D$ is bore diameter, $F$ is accelerating force and $p$ is available air pressure [^R0489]
- Piston area relation: $\frac{F}{p} = A = \frac{\pi D^2}{4}$, where $A$ is piston area, $F$ force, $p$ pressure and $D$ bore diameter [^R0489]

# Practical guidance
- Select the accelerator type by balancing cost against required tolerance: pneumatic is cheapest but least accurate, while rack and pinion with closed-loop control is the most versatile [^R0489]
- Use gradual cam profiles to reduce impact and accelerating force [^R0489]
- Use a positive stop with kick-out acceleration to raise buckling-limited forming speed by 100 to 200% [^R0489]

# Related concepts

- [positive stop](/tooling_equipment/positive-stop.md)

[^R0489]: Roll Forming Handbook (2005), p. 79, 80, 81, 82, 83, 84
