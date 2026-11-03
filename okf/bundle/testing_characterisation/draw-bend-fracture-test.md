---
type: Test Method
title: draw-bend fracture test
description: A plane strain draw-bend fracture test that mimics drawing, bending and straightening of sheet over a die radius to reveal necking or shear fracture.
tags:
- sheet metal
- fracture test
- draw-bend
- necking
- shear fracture
- plane strain
sources:
- id: R0053
  resource: /references/R0053.md
  title: Finite Element and Analytical Study of Plane Strain Draw-Bend Failure of Advanced High Strength Steels
- id: R0055
  resource: /references/R0055.md
  title: Advanced Failure Prediction Methods in Sheet Metal Forming - 5th Forming Technology Forum Zurich 2012 Proceedings
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
The draw-bend fracture test is a modification of the draw-bend test used for friction and springback. It is a plane strain test that mimics sheet being drawn, stretched, bent and straightened over a die radius. Depending on die radius, forming speed and friction, it can detect either normal necking (plastic localization) or shear fracture.[^R0053][^R0055]

# Key facts

### Fracture modes
- The test can detect both normal plastic localization/necking and shear fracture, depending on die radius, forming speed and friction.[^R0053][^R0055]

### Grip control
- A fixed ratio of back-grip to front-grip speed guarantees forward sample movement over the die radius, so fracture always occurs on the front leg.[^R0053][^R0055]
- Front and back grips move at constant speeds V1 and V2 respectively, which differs from back-force-controlled tests.[^R0053][^R0055]
- Back-force-controlled tests gave results that were hard to interpret.[^R0053]

### Reported simulation settings
- Front grip speed was 51 mm/s with a back-to-front speed ratio of 0.[^R0053]
- A Coulomb friction coefficient of 0.06 matched the grip forces.[^R0053]
- Simulation ran until the load dropped due to localization.[^R0053]

# Equations
- $V_1$: constant speed of the front grip (51 mm/s in the reported simulations).[^R0053][^R0055]
- $V_2$: constant speed of the back grip; the back-to-front speed ratio $V_2/V_1$ was 0 in the reported simulations.[^R0053][^R0055]
- $\mu$: Coulomb friction coefficient (0.06 in the reported simulations).[^R0053]

# Practical guidance
- Use a fixed back-to-front grip speed ratio rather than back-force control so that the sample always moves forward over the die radius and fracture occurs on the front leg.[^R0053][^R0055]

# Related concepts

- [shear fracture](/formability_failure/shear-fracture.md)
- [springback](/springback_residual/springback.md)
- [coulomb friction](/tribology/coulomb-friction.md)
- [plane strain](/plasticity/plane-strain.md)
- [dual phase steel](/hardening_microstructure/dual-phase-steel.md)
- [coefficient of friction](/tribology/coefficient-of-friction.md)

[^R0053]: Finite Element and Analytical Study of Plane Strain Draw-Bend Failure of Advanced High Strength Steels (2010), p. 2, 3
[^R0055]: Advanced Failure Prediction Methods in Sheet Metal Forming - 5th Forming Technology Forum Zurich 2012 Proceedings (2012), p. 106
