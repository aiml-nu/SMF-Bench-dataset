---
type: Model
title: invariance of strain distribution to material strength and strain rate
description: For displacement-driven problems obeying a power-law strain-hardening and strain-rate-sensitive law, the plastic strain distribution is independent of strength constant and imposed deformation velocity.
tags: []
sources:
- id: R0579
  resource: /references/R0579.md
  title: 'Chapter 8: sheetmetal formability tests - in Metal Forming Analysis (R.H. Wagoner, J.-L. Chenot)'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

For displacement-driven problems obeying a power-law strain-hardening and strain-rate-sensitive law, the plastic strain distribution is independent of strength constant and imposed deformation velocity.

# Key facts

- For a material obeying sigma = k eps^n eps_dot^m with displacement boundary conditions, plastic strain distribution is independent of strength constant k and strain rate.[^R0579]
- Equilibrium is unchanged when a constant multiplies both sides of the nodal force balance, so changing k or scaling strain rate by a common factor does not alter strains.[^R0579]
- The invariance breaks down with deformation-induced heating, and at very high strain rates (above about 10^2 per second) where inertia matters.[^R0579]
- Industrial differences in strain distribution between slow and fast presses are better explained by varying rate sensitivity, lubricant viscosity, or heating than by rate sensitivity alone.[^R0579]

# Equations

- $\sigma = k\varepsilon^n\dot{\varepsilon}^m$ — Power-law flow stress: k strength constant, epsilon strain, n strain-hardening exponent, epsilon-dot strain rate, m strain-rate sensitivity[^R0579]

# Related concepts

- [strain hardening exponent](/hardening_microstructure/strain-hardening-exponent.md)
- [strain rate sensitivity](/rate_temperature/strain-rate-sensitivity.md)
- [tensile test](/testing_characterisation/tensile-test.md)

[^R0579]: Chapter 8: sheetmetal formability tests - in Metal Forming Analysis (R.H. Wagoner, J.-L. Chenot) (2001), p. 1, 2, 3
