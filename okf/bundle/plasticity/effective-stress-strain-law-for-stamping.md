---
type: Model
title: effective stress strain law for stamping
description: Power-law hardening relation with an initial yield offset used to convert effective quantities into major stress and tension.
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

Power-law hardening relation with an initial yield offset used to convert effective quantities into major stress and tension.

# Key facts

- The effective stress-strain law with an initial yield offset is sigma = K(epsilon_0 + epsilon)^n, which is combined with plane strain relations to give major stress.[^R0561]

# Equations

- $\sigma = K(\varepsilon_0+\varepsilon)^n$ — Effective flow stress; K strength coefficient, epsilon_0 initial offset, epsilon effective strain, n hardening exponent.[^R0561]

# Related concepts

- [plane strain stamping model](/process_design_simulation/plane-strain-stamping-model.md)
- [strain hardening exponent](/hardening_microstructure/strain-hardening-exponent.md)

[^R0561]: 4 Simplified stamping analysis - in Mechanics of Sheet Metal Forming, 2nd ed. (Z. Marciniak, J.L. Duncan, S.J. Hu) (2002), p. 3
