---
type: Model
title: strain-hardening viscoplasticity
description: Constitutive description in which flow stress depends on both equivalent strain and equivalent strain rate, so loading speed affects bending response.
tags: []
sources:
- id: R0550
  resource: /references/R0550.md
  title: Tube and Sheet Metal Forming Processes and Applications (ed. G. Centeno)
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Constitutive description in which flow stress depends on both equivalent strain and equivalent strain rate, so loading speed affects bending response.

# Key facts

- Viscoplastic or strain-hardening viscoplastic constitutive equations are required to analyse some bending processes adequately, since rate effects change the result.[^R0550]
- In the illustrative model, the yield function is the product of Swift's strain-hardening law and a Herschel-Bulkley viscoplastic rate term with lambda=0.73, nu=0.17 and n=0.2.[^R0550]
- The bending moment increases as the dimensionless loading-speed parameter gamma increases, and the increase is sharper for smaller gamma values.[^R0550]

# Equations

- $\Phi(\varepsilon_{eq},\xi_{eq})=(1+\lambda\varepsilon_{eq})^{\nu}\left(1+\frac{\xi_{eq}}{\xi_0}\right)^{n}$ — Yield function as product of strain-hardening term (lambda, nu) and strain-rate term (n) with reference strain rate xi_0; equivalent strain eps_eq and equivalent strain rate xi_eq.[^R0550]

# Related concepts

- [plane strain bending under tension](/formability_failure/plane-strain-bending-under-tension.md)
- [bending moment](/springback_residual/bending-moment.md)
- [equivalent strain](/plasticity/equivalent-strain.md)

[^R0550]: Tube and Sheet Metal Forming Processes and Applications (ed. G. Centeno) (2022), p. 30, 32
