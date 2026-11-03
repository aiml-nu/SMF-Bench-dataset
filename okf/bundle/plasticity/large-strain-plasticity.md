---
type: Model
title: large strain plasticity
description: Large strain plasticity describes finite-strain plastic behaviour by tracking a plastic deformation gradient, typically using a multiplicative decomposition of the deformation gradient.
tags:
- plasticity
- large strain
- deformation gradient
- finite strain
- multiplicative decomposition
sources:
- id: R0077
  resource: /references/R0077.md
  title: Structural Mechanics Module User's Guide
- id: R0343
  resource: /references/R0343.md
  title: Necking of an Elastoplastic Metal Bar (Nonlinear Structural Materials Module Application Library)
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Large strain plasticity is a plasticity formulation for large deformations in which the plastic deformation is represented by a plastic deformation gradient rather than directly as a plastic strain. It relies on a multiplicative decomposition of the deformation gradient and is recommended when elastic and/or plastic strains exceed about 10%. [^R0077][^R0343]

# Key facts
- In large strain plasticity the plastic deformation is represented by a plastic deformation gradient $F_{pl}$ rather than directly as a strain. [^R0077]
- The plastic Green-Lagrange strain is computed from $F_{pl}$ as one half of $F_{pl}^T F_{pl}$ minus the identity. [^R0077]
- The multiplicative decomposition of deformation gradients is recommended when elastic and/or plastic strains exceed 0.1 (10%). [^R0343]
- The multiplicative formulation is typically enabled by choosing a Total Lagrangian formulation in the geometric nonlinearity settings of the linear elastic material. [^R0343]

# Equations
- $\varepsilon_{pl}=\tfrac{1}{2}(F_{pl}^{T}F_{pl}-I)$, where $\varepsilon_{pl}$ is the plastic Green-Lagrange strain, $F_{pl}$ is the plastic deformation gradient, and $I$ is the identity tensor. [^R0077]

# Practical guidance
- Use the multiplicative decomposition of deformation gradients when elastic and/or plastic strains are expected to exceed about 10%. [^R0343]
- Enable the multiplicative formulation by selecting a Total Lagrangian formulation in the geometric nonlinearity settings of the linear elastic material. [^R0343]

# Related concepts

- [multiplicative decomposition](/plasticity/multiplicative-decomposition.md)
- [green-lagrange strain](/plasticity/green-lagrange-strain.md)
- [necking](/formability_failure/necking.md)
- [isotropic hardening](/hardening_microstructure/isotropic-hardening.md)

[^R0077]: Structural Mechanics Module User's Guide (2017), p. 215
[^R0343]: Necking of an Elastoplastic Metal Bar (Nonlinear Structural Materials Module Application Library) (2023), p. 8, 11
