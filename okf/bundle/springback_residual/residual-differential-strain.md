---
type: Model
title: residual differential strain
description: Springback measure defined as the drop in strain difference between outer and inner surfaces of the sheet from the loaded to the unloaded state, requiring only surface stress states.
tags: []
sources:
- id: R0070
  resource: /references/R0070.md
  title: Analytical prediction of springback based on residual differential strain during sheet metal bending
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Springback measure defined as the drop in strain difference between outer and inner surfaces of the sheet from the loaded to the unloaded state, requiring only surface stress states.

# Key facts

- Springback in the residual differential strain model is defined as the fraction of the loaded surface strain difference that is recovered on unloading, rather than as an angular change.[^R0070]
- The residual differential strain model needs only the stress state on the outer and inner surfaces, not the full through-thickness stress distribution, and gives simpler equations than the bending moment model.[^R0070]
- For zero applied tension the bending moment model predicts about 25 percent more springback than the residual differential strain model.[^R0070]
- The residual differential strain model shows only slight springback reduction with applied strain until a transition value is reached, after which springback drops sharply and merges with the bending moment model.[^R0070]

# Equations

- $SB = \frac{\varepsilon_l - \varepsilon_u}{\varepsilon_l}$ — SB is springback; epsilon_l is the outer-minus-inner strain difference while loaded, epsilon_u the same difference after unloading.[^R0070]

# Related concepts

- [springback](/springback_residual/springback.md)
- [bending moment model](/springback_residual/bending-moment-model.md)
- [applied tension](/springback_residual/applied-tension.md)
- [strain hardening exponent](/hardening_microstructure/strain-hardening-exponent.md)

[^R0070]: Analytical prediction of springback based on residual differential strain during sheet metal bending (2008), p. 2, 4, 10, 11, 12, 13
