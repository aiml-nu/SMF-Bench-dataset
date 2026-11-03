---
type: Model
title: plane strain stamping model
description: Two-dimensional simplified model of a draw die section in plane strain, used to estimate strains, thickness, tensions and forces.
tags: []
sources:
- id: R0561
  resource: /references/R0561.md
  title: 4 Simplified stamping analysis - in Mechanics of Sheet Metal Forming, 2nd ed. (Z. Marciniak, J.L. Duncan, S.J. Hu)
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Two-dimensional simplified model of a draw die section in plane strain, used to estimate strains, thickness, tensions and forces.

# Key facts

- In plane strain the strain perpendicular to the section is zero, the minor strain is zero and the thickness strain is minus the major strain, so thickness decreases as strain increases.[^R0561]
- The thickness is given by t = t0 exp(-epsilon1), so the thickness decreases exponentially with the major strain.[^R0561]
- The model is an approximation for real three-dimensional parts; bending and unbending at the die corner, which causes work hardening and thinning, can reduce the strain at which tension peaks and lead to early side-wall failure.[^R0561]

# Equations

- $t = t_0\exp(-\varepsilon_1)$ — Current sheet thickness from initial thickness t_0 and major strain epsilon_1 in plane strain.[^R0561]

# Related concepts

- [plane stress](/plasticity/plane-stress.md)
- [limit strain](/formability_failure/limit-strain.md)
- [bending under tension](/formability_failure/bending-under-tension.md)

[^R0561]: 4 Simplified stamping analysis - in Mechanics of Sheet Metal Forming, 2nd ed. (Z. Marciniak, J.L. Duncan, S.J. Hu) (2002), p. 3, 4, 10
