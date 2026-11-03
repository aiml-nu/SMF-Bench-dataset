---
type: Operation
title: radial return algorithm
description: Elastic predictor, plastic corrector stress update used in the VUMAT subroutines to implement yield criteria.
tags: []
sources:
- id: R0389
  resource: /references/R0389.md
  title: Analysis of Wrinkling in Deep Drawing Processes
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Elastic predictor, plastic corrector stress update used in the VUMAT subroutines to implement yield criteria.

# Key facts

- The trial elastic stress is computed first; if it lies inside the current yield surface the step is elastic, otherwise a plastic correction returns the stress to the surface.[^R0389]
- The radial return algorithm was chosen because past studies reported reasonable results for implementing new yield criteria.[^R0389]

# Equations

- $\sigma^{(n+1)}_{ij}=(\sigma^{trial}_{ij})^{(n+1)}-2\mu\Delta\epsilon^p_{ij}$ — Plastic corrector: updated stress equals trial stress minus twice shear modulus times plastic strain increment.[^R0389]

# Related concepts

- [explicit central-difference time integration](/process_design_simulation/explicit-central-difference-time-integration.md)
- [VUMAT user subroutine](/process_design_simulation/vumat-user-subroutine.md)

[^R0389]: Analysis of Wrinkling in Deep Drawing Processes (2019), p. 55, 56
