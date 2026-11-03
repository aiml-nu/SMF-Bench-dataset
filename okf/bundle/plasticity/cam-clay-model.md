---
type: Model
title: cam-clay model
description: Modified Cam-clay constitutive model for soils, defined by elastic parameters, M, swelling and compression indices and void ratio at reference pressure.
tags: []
sources:
- id: R0077
  resource: /references/R0077.md
  title: Structural Mechanics Module User's Guide
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Modified Cam-clay constitutive model for soils, defined by elastic parameters, M, swelling and compression indices and void ratio at reference pressure.

# Key facts

- The Cam-Clay Material node requires the Geomechanics Module and needs a pore fluid pressure, defaulting to 1 atm.[^R0077]
- The Cam-Clay M parameter can be matched to the Mohr-Coulomb criterion by matching the slope of the virgin consolidation line to the angle of internal friction.[^R0077]
- A nearly incompressible option adds the negative mean pressure as an extra dependent variable using a mixed formulation.[^R0077]

# Related concepts

- [geometric nonlinearity](/process_design_simulation/geometric-nonlinearity.md)
- [soil plasticity](/plasticity/soil-plasticity.md)

[^R0077]: Structural Mechanics Module User's Guide (2017), p. 450
