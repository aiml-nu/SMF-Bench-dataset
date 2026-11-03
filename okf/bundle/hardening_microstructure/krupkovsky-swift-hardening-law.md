---
type: Equation
title: krupkovsky-swift hardening law
description: Strain hardening law relating equivalent stress to equivalent plastic strain, valid only below necking.
tags: []
sources:
- id: R0321
  resource: /references/R0321.md
  title: Introduction to Sheet Metal Forming Processes
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Strain hardening law relating equivalent stress to equivalent plastic strain, valid only below necking.

# Key facts

- The law is valid only below the necking point.[^R0321]
- It is obtained by modifying the Hollomon law so that the stress at zero strain equals the yield stress; high strain hardening coefficients benefit stretched parts.[^R0321]
- The hardening coefficient n is obtained by linear regression on a log-log plot and depends strongly on the strain window used.[^R0321]

# Equations

- $\sigma = k(\varepsilon_0+\varepsilon_p)^n$ — Equivalent stress sigma versus equivalent plastic strain; k strength coefficient, epsilon_0 offset, n strain hardening coefficient.[^R0321]
- $k = R_m e^{-n} n^{-n}$ — Coefficient k from ultimate tensile strength Rm and hardening coefficient n, since true strain at necking equals n.[^R0321]
- $\varepsilon_0 = \sigma_y / k^{1/n}$ — Offset strain from yield stress sigma_y and k, so the curve passes through yield at zero plastic strain.[^R0321]

# Related concepts

- [necking](/formability_failure/necking.md)
- [yield stress](/plasticity/yield-stress.md)
- [ultimate tensile strength](/plasticity/ultimate-tensile-strength.md)
- [strain hardening](/hardening_microstructure/strain-hardening.md)

[^R0321]: Introduction to Sheet Metal Forming Processes (2001), p. 22, 23
