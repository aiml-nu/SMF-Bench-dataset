---
type: Model
title: total potential energy
description: Variational functional whose stationarity (delta Pi = 0) yields the equilibrium equations; used as the basis of the displacement finite element formulation for plane stress.
tags: []
sources:
- id: R0121
  resource: /references/R0121.md
  title: The Plane Stress Problem (Chapter 14, Introduction to Finite Element Methods)
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Variational functional whose stationarity (delta Pi = 0) yields the equilibrium equations; used as the basis of the displacement finite element formulation for plane stress.

# Key facts

- The total potential energy is the internal strain energy minus the work of applied body and boundary forces.[^R0121]
- The internal strain energy of a plane stress plate is one half the integral over the area of thickness times the strain energy density, written as one half e transpose E e.[^R0121]
- The Weak Form based on total potential energy makes internal equilibrium and stress boundary conditions weak links, and the displacement finite element formulation is based on this weak form.[^R0121]

# Equations

- $\Pi = U - W$ — Total potential energy: U internal strain energy, W potential of applied forces[^R0121]
- $U=\frac{1}{2}\int_\Omega h\,\boldsymbol{\sigma}^T\boldsymbol{e}\,d\Omega=\frac{1}{2}\int_\Omega h\,\boldsymbol{e}^T\mathbf{E}\boldsymbol{e}\,d\Omega$ — Internal energy in terms of stresses or strains; h thickness, E stress-strain matrix[^R0121]
- $W=\int_\Omega h\,\mathbf{u}^T\mathbf{b}\,d\Omega+\int_{\Gamma_t} h\,\mathbf{u}^T\hat{\mathbf{t}}\,d\Gamma$ — External work from body forces b and prescribed boundary tractions t-hat[^R0121]

# Related concepts

- [finite element stiffness matrix](/process_design_simulation/finite-element-stiffness-matrix.md)
- [plane stress](/plasticity/plane-stress.md)

[^R0121]: The Plane Stress Problem (Chapter 14, Introduction to Finite Element Methods) (), p. 9
