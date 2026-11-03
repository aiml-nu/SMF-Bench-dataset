---
type: Model
title: ductile damage model for sheet metal failure
description: Continuum damage mechanics approach in which a damage variable evolves with plastic deformation and modifies the hardening law, used to predict fracture in sheet forming.
tags: []
sources:
- id: R0055
  resource: /references/R0055.md
  title: Advanced Failure Prediction Methods in Sheet Metal Forming - 5th Forming Technology Forum Zurich 2012 Proceedings
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Continuum damage mechanics approach in which a damage variable evolves with plastic deformation and modifies the hardening law, used to predict fracture in sheet forming.

# Key facts

- The damage variable can be decoupled from the stress update: the stress and plastic multiplier are first computed with the conventional Hill model, then the new damage state is found by solving the backward Euler discrete form of the damage evolution equation, which allows fast inclusion in an existing constitutive model with minor code changes.[^R0055]
- In U-Rail benchmark the damage model predicted failure at a punch displacement of 37.5 mm with a friction coefficient of 0.18, in accordance with the experimental failure at 36.4 mm, showing that lubrication between sheet and blank holder/die strongly influences predicted displacement to failure.[^R0055]
- In the warping geometry benchmark the damage model predicted fracture at 17.67 mm punch displacement with a blank holder force of 200 kN, versus experimental failure at 15 mm.[^R0055]
- In the cross shape benchmark, higher friction shifts the predicted macro-crack initiation site from the cross edge toward the cross centre and from the die radius to the vertical wall.[^R0055]

# Equations

- $\dot{D}=\dot{\gamma}\,\partial\Psi/\partial Y$ — Damage evolution rate with plastic multiplier gamma and energy release rate Y (symbols reconstructed from garbled text, shown schematically)[^R0055]

# Related concepts

- [ductile fracture](/formability_failure/ductile-fracture.md)
- [forming limit diagram](/formability_failure/forming-limit-diagram.md)
- [friction](/tribology/friction.md)
- [hardening](/hardening_microstructure/hardening.md)

[^R0055]: Advanced Failure Prediction Methods in Sheet Metal Forming - 5th Forming Technology Forum Zurich 2012 Proceedings (2012), p. 118, 119, 120
