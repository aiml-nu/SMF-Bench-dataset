---
type: Property
title: unbending strain
description: A strain state variable computed from the change in element curvature relative to its maximum past curvature, indicating movement of material over a tool radius.
tags: []
sources:
- id: R0518
  resource: /references/R0518.md
  title: Prediction and assessment of skid line formation during deep drawing of sheet metal components by using FEM simulation
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

A strain state variable computed from the change in element curvature relative to its maximum past curvature, indicating movement of material over a tool radius.

# Key facts

- Unbending strain is calculated by subtracting the maximum curvature the element has experienced so far from its current curvature and multiplying by half the sheet thickness.[^R0518]
- Unbending strain indicates material movement over a tool radius and hence a possible skid line, but gives no information on skid line characteristics; it detects skid lines at higher blank holder forces but is weak for exact prediction across blank holder forces and punch radii.[^R0518]

# Equations

- $\varepsilon_{ubs}=\frac{t}{2}\left(\kappa_{current}-\kappa_{max,past}\right)$ — Unbending strain: sheet thickness t times half of the difference between current curvature and the maximum curvature reached earlier by the element.[^R0518]

# Related concepts

- [skid line](/quality_defects/skid-line.md)
- [thinning](/formability_failure/sheet-thinning.md)
- [major strain](/plasticity/major-strain.md)
- [punch radius](/tooling_equipment/punch-radius.md)

[^R0518]: Prediction and assessment of skid line formation during deep drawing of sheet metal components by using FEM simulation (2021), p. 5
