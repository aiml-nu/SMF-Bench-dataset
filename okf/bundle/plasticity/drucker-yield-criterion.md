---
type: Model
title: drucker yield criterion
description: 'Drucker yield criterion: an isotropic yield criterion depending on the second and third stress-deviator invariants, lying between Tresca and von Mises.'
tags:
- yield criterion
- drucker
- isotropic yielding
- stress invariants
- aluminium sheet
- plasticity
sources:
- id: R0032
  resource: /references/R0032.md
  title: Yield criteria for anisotropic elasto-plastic metals
- id: R0047
  resource: /references/R0047.md
  title: Stress-Invariants-Based Anisotropic Yield Functions and Its Application to Sheet Metal Plasticity
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
The Drucker yield criterion is an isotropic yield criterion that includes the third stress invariant in addition to the second. It depends on the second and third invariants of the stress deviator, controlled by a curvature parameter c. Its yield surface lies between the Tresca and von Mises yield surfaces [^R0047][^R0032].

# Key facts
- The Drucker yield surface lies between the Tresca and von Mises yield surfaces [^R0047].
- Drucker's yield function is known to predict the plastic behaviour of aluminium sheets particularly well [^R0047].
- In the modified Drucker criterion the curvature parameter c lies between -3.375 and 2.25 [^R0032].

# Equations
- $J_2=\tfrac{1}{2}S_{ij}S_{ij}$ is the second invariant of the stress deviator $S_{ij}$, and $J_3=\tfrac{1}{3}S_{ij}S_{jk}S_{ki}$ is the third invariant of the stress deviator $S_{ij}$ [^R0032].

# Related concepts

- [von mises yield criterion](/plasticity/von-mises-yield-criterion.md)
- [plastic anisotropy](/plasticity/plastic-anisotropy.md)
- [stress invariants](/plasticity/stress-invariants.md)
- [cazacu-barlat yield function](/plasticity/cazacu-barlat-yield-function.md)

[^R0032]: Yield criteria for anisotropic elasto-plastic metals (1995), p. 7
[^R0047]: Stress-Invariants-Based Anisotropic Yield Functions and Its Application to Sheet Metal Plasticity (2023), p. 2
