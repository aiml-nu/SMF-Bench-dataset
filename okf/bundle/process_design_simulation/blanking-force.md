---
type: Property
title: blanking force
description: The punch force needed to shear the part, estimated from developed cut length, thickness and maximum tensile strength with an empirical factor.
tags: []
sources:
- id: R0480
  resource: /references/R0480.md
  title: 'Fine-Edge Blanking (ASM Handbook Vol. 14B, Metalworking: Sheet Forming)'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

The punch force needed to shear the part, estimated from developed cut length, thickness and maximum tensile strength with an empirical factor.

# Key facts

- The blanking force depends on the developed cut length, material thickness and maximum tensile strength, multiplied by an empirical factor of about 0.9.[^R0480]
- Fine-blanking requires the pressure on a piercing punch to stay below the compressive yield strength of the tool material, which limits the allowable sheet thickness to hole diameter ratio.[^R0480]

# Equations

- $F_S = L \cdot s \cdot R_m \cdot f_1$ — Blanking force F_S (N): L developed cut length (mm), s material thickness (mm), R_m maximum tensile strength (N/mm2), f_1 empirical factor about 0.9.[^R0480]
- $F_R = L_R \cdot h \cdot R_m \cdot f_2$ — Vee-ring force F_R (N): L_R developed vee-ring length (mm), h vee-ring height (mm), R_m tensile strength, f_2 empirical factor about 4.[^R0480]
- $s/d \le R_{p0.2}/(4.4 \cdot R_m \cdot 0.9)$ — Maximum thickness-to-hole-diameter ratio for feasible fine-blanking of a piercing punch, where R_p0.2 is tool compressive yield strength and R_m is the work material tensile strength.[^R0480]

# Related concepts

- [counterforce](/tooling_equipment/counterforce.md)
- [vee-ring](/tooling_equipment/vee-ring.md)
- [tool material](/tooling_equipment/tool-material.md)

[^R0480]: Fine-Edge Blanking (ASM Handbook Vol. 14B, Metalworking: Sheet Forming) (2006), p. 4
