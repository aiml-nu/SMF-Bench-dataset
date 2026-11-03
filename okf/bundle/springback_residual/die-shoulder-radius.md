---
type: Property
title: die shoulder radius
description: The bend radius at the die edge over which the strip bends, whose ratio to sheet thickness is a key springback parameter.
tags:
- die radius
- springback
- bending
- tooling
- sheet metal
sources:
- id: R0401
  resource: /references/R0401.md
  title: Work-hardening Behavior and Springback Simulation of Lean Duplex Stainless Steel (NSSC 2120)
- id: R0460
  resource: /references/R0460.md
  title: Bending Under Tension Test with Direct Friction Measurement
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
The die shoulder radius is the bend radius at the edge of the die over which the strip bends. Its ratio to sheet thickness, r_d/t, is treated as a key springback parameter. A larger die shoulder radius changes the strain difference between bending and unbending. The standard value is 5 mm, and smaller radii are obtained with square pins.

# Key facts

### Springback and wall warping
- Optimizing the die shoulder radius to sheet thickness ratio (r_d/t) is a known measure to reduce springback of wall warping [^R0401]
- A larger die shoulder bend radius increases the strain difference between bending and unbending and changes springback [^R0401]

### Standard values and tooling
- The standard die shoulder radius is 5 mm, equal to half the diameter of a 10 mm round tool pin [^R0460]
- Smaller radii (1 to 5 mm) are obtained with square pins having a smaller edge radius [^R0460]

# Equations
- $r_d/t$, where $r_d$ is the die shoulder radius and $t$ is the sheet thickness [^R0401]

# Related concepts

- [springback](/springback_residual/springback.md)
- [die clearance](/tooling_equipment/punch-die-clearance.md)
- [normal pressure in bending under tension](/tribology/normal-pressure-in-bending-under-tension.md)
- [bending under tension test](/testing_characterisation/tension-bending-test.md)

[^R0401]: Work-hardening Behavior and Springback Simulation of Lean Duplex Stainless Steel (NSSC 2120) (2021), p. 3
[^R0460]: Bending Under Tension Test with Direct Friction Measurement (2006), p. 2, 3
