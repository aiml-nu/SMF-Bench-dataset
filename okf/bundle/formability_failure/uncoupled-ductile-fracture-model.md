---
type: Model
title: uncoupled ductile fracture model
description: Fracture model where a critical strain surface defines crack initiation from accumulated equivalent plastic strain, computationally efficient.
tags: []
sources:
- id: R0509
  resource: /references/R0509.md
  title: Uncertainty quantification for conical hole expansion test of DP800 sheet metal
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Fracture model where a critical strain surface defines crack initiation from accumulated equivalent plastic strain, computationally efficient.

# Key facts

- In an uncoupled ductile fracture model a critical fracture strain surface is defined before simulation, and a crack starts when accumulated equivalent plastic strain exceeds it.[^R0509]
- For hole expansion only the uniaxial tension critical fracture strain is needed because outer-radius elements deform in uniaxial tension.[^R0509]

# Equations

- $D(\bar{\varepsilon}^p,\eta,\theta)=\int_0^{\bar{\varepsilon}^p}\frac{d\bar{\varepsilon}^p}{\varepsilon_f^*(\eta,\theta)}$ — Damage indicator; epsilon^p equivalent plastic strain, eta stress triaxiality, theta Lode parameter, epsilon_f* fracture strain[^R0509]

# Related concepts

- [fracture strain](/formability_failure/fracture-strain.md)
- [damage indicator](/formability_failure/damage-indicator.md)
- [edge fracture](/quality_defects/edge-fracture.md)

[^R0509]: Uncertainty quantification for conical hole expansion test of DP800 sheet metal (2024), p. 5, 11
