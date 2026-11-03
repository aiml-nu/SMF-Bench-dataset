---
type: Model
title: orthotropic plasticity
description: Plastic behaviour of sheet with three mutually perpendicular symmetry axes, represented by yield loci with coefficients F, G, H.
tags: []
sources:
- id: R0286
  resource: /references/R0286.md
  title: 'Differential Hardening in Sheet Metal Under Biaxial Loading: A Theoretical Framework'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Plastic behaviour of sheet with three mutually perpendicular symmetry axes, represented by yield loci with coefficients F, G, H.

# Key facts

- Yield loci for an orthotropic sheet can be represented as ellipses in stress space with coefficients F, G, H, requiring F plus G equal to 1 over sigma squared and FG plus GH plus HF positive.[^R0286]
- Sheets with in-plane isotropy have F equal to G; the example with F/G and G equal to H gives a non-symmetric yield function.[^R0286]

# Equations

- $(G+H)\sigma_1^2-2H\sigma_1\sigma_2+(F+H)\sigma_2^2=1$ — Elliptical yield locus in principal stresses sigma1, sigma2; F, G, H are Hill orthotropy coefficients[^R0286]

# Related concepts

- [yield locus](/plasticity/yield-locus.md)
- [texture development](/hardening_microstructure/texture-development.md)
- [von mises yield criterion](/plasticity/von-mises-yield-criterion.md)

[^R0286]: Differential Hardening in Sheet Metal Under Biaxial Loading: A Theoretical Framework (1992), p. 6, 8
