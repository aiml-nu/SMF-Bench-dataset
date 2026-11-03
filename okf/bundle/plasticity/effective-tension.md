---
type: Property
title: effective tension
description: Representative constant tension T used in the simple shell theory; assumed to remain constant during forming as flow stress times thickness.
tags: []
sources:
- id: R0564
  resource: /references/R0564.md
  title: 7 Simplified analysis of circular shel - in Mechanics of Sheet Metal Forming, 2nd ed. (Z. Marciniak, J.L. Duncan, S.J. Hu)
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Representative constant tension T used in the simple shell theory; assumed to remain constant during forming as flow stress times thickness.

# Key facts

- The key simplifying assumption is that the yielding tension T stays constant, meaning strain hardening balances thinning so that flow stress times thickness is constant.[^R0564]
- Assuming constant effective tension is usually a better approximation than assuming a rigid perfectly plastic material, though it introduces some error.[^R0564]
- For a material with stress-strain law sigma = K(eps0 + eps)^n, an approximate effective tension is T = K eps0^n t0, which may underestimate T when eps0 is very small.[^R0564]

# Equations

- $T = K\varepsilon_0^{\,n} t_0$ — Approximate effective tension for power-law hardening K, strain offset eps0, hardening exponent n and initial thickness t0.[^R0564]

# Related concepts

- [strain hardening](/hardening_microstructure/strain-hardening.md)
- [tresca yield criterion](/plasticity/tresca-yield-criterion.md)
- [axisymmetric shell](/process_design_simulation/axisymmetric-shell.md)

[^R0564]: 7 Simplified analysis of circular shel - in Mechanics of Sheet Metal Forming, 2nd ed. (Z. Marciniak, J.L. Duncan, S.J. Hu) (2002), p. 1, 4, 9
