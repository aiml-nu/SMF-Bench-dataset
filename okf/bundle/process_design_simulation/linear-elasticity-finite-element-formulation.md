---
type: Model
title: linear elasticity finite element formulation
description: Energy-based finite-element formulation of Hooke's law displacement problems, yielding a stiffness system minimised over nodal displacements.
tags: []
sources:
- id: R0582
  resource: /references/R0582.md
  title: 'Chapter 4: typical finite elements - in Metal Forming Analysis (R.H. Wagoner, J.-L. Chenot)'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Energy-based finite-element formulation of Hooke's law displacement problems, yielding a stiffness system minimised over nodal displacements.

# Key facts

- The elastic problem is solved by minimising the energy functional with prescribed displacements on part of the boundary and prescribed traction on the remainder.[^R0582]
- Hooke's law in tensor form is σ = λ tr(ε) I + 2με, with Lamé constants λ and μ.[^R0582]

# Equations

- $I(u)=\frac12\int_\Omega \varepsilon:D:\varepsilon\,dV-\int_{\partial\Omega_s} T^d\cdot u\,dS$ — Elastic energy functional; ε strain, D elastic tensor, T^d prescribed surface traction, u displacement.[^R0582]
- $\sigma=\lambda\,\mathrm{tr}(\varepsilon)\,I+2\mu\varepsilon$ — Hooke's law; λ and μ are Lamé coefficients, ε strain tensor, I identity tensor.[^R0582]

# Related concepts

- [stiffness matrix](/process_design_simulation/stiffness-matrix.md)
- [incompressibility](/process_design_simulation/incompressibility.md)

[^R0582]: Chapter 4: typical finite elements - in Metal Forming Analysis (R.H. Wagoner, J.-L. Chenot) (2001), p. 16, 17
