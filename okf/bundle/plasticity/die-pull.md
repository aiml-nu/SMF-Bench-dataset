---
type: Equation
title: die pull
description: Force needed to draw stock (wire) through a die, computed from average true stress and the area reduction, valid only under frictionless conditions.
tags: []
sources:
- id: R0493
  resource: /references/R0493.md
  title: Mod-1 Lec-7 Sheet Metal Operations (Manufacturing Processes I)
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Force needed to draw stock (wire) through a die, computed from average true stress and the area reduction, valid only under frictionless conditions.

# Key facts

- Die pull under frictionless conditions is computed from the average true stress of the material in the die gap multiplied by the final cross-sectional area and the ratio of original to final area; the formula is valid only for frictionless conditions.[^R0493]
- Average true stress for die pull must be taken from the true stress of the material while inside the die, not from the nominal stress-strain curve.[^R0493]

# Equations

- $F = Y_{avg} \, A_f \, \ln\left(\frac{A_o}{A_f}\right)$ — F is die pull force, Y_avg is average true flow stress in the die gap, A_o and A_f are original and final cross-sectional areas. The transcript states the ratio A_o/A_f; the logarithmic form is the standard form and is given here as the formula the speaker described.[^R0493]

# Related concepts

- [wiredrawing](/plasticity/wiredrawing.md)

[^R0493]: Mod-1 Lec-7 Sheet Metal Operations (Manufacturing Processes I) (2009), p. 1, 2
