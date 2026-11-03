---
type: Equation
title: hooke's law
description: Linear elastic relation between stress and strain, used here for normal components to distinguish plane stress from plane strain.
tags: []
sources:
- id: R0123
  resource: /references/R0123.md
  title: Plane Stress and Strain
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Linear elastic relation between stress and strain, used here for normal components to distinguish plane stress from plane strain.

# Key facts

- Hooke's law relates normal stresses and strains through Young's modulus and Poisson's ratio, and the plane stress and plane strain assumptions change how the three normal components interact.[^R0123]
- The Poisson effect causes a nonzero strain in the direction of zero stress, which is a common source of confusion when applying Hooke's law.[^R0123]

# Equations

- $\epsilon_{ij}=\frac{1}{E}[(1+\nu)\sigma_{ij}-\nu\delta_{ij}\sigma_{kk}]$ — Strain from stress in tensor form; E Young's modulus, nu Poisson's ratio, delta Kronecker delta, sigma_kk trace of stress.[^R0123]
- $\sigma_{ij}=\frac{E}{(1+\nu)}[\epsilon_{ij}+\frac{\nu}{(1-2\nu)}\delta_{ij}\epsilon_{kk}]$ — Stress from strain in tensor form, inverse of the strain-stress relation.[^R0123]

# Related concepts

- [plane stress](/plasticity/plane-stress.md)
- [plane strain](/plasticity/plane-strain.md)
- [poisson's ratio](/plasticity/poisson-s-ratio.md)
- [young's modulus](/plasticity/young-s-modulus.md)

[^R0123]: Plane Stress and Strain (), p. 2, 4
