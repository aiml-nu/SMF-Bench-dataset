---
type: Operation
title: line search
description: Technique that scales a Newton correction by a factor chosen to minimise residual force or potential energy along the search direction, improving convergence robustness.
tags:
- line search
- newton method
- damping
- equilibrium iteration
- residual force
- sheet metal forming
sources:
- id: R0051
  resource: /references/R0051.md
  title: 'Limit state analysis: Adaptive finite element upper and lower bound approach to the evaluation of the limit load of a Von Mises rigid-plastic material body in plane stress'
- id: R0578
  resource: /references/R0578.md
  title: 'Chapter 11: sheetforming analysis - in Metal Forming Analysis (R.H. Wagoner, J.-L. Chenot)'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
A line search is a damping technique that scales the Newton velocity or displacement increment by a factor chosen to make the iteration converge. The factor is picked so the residual force is minimised, or the internal force becomes orthogonal to the search direction. It is needed when the trial solution is far from the true solution, for example after sudden contact or boundary changes. [^R0578][^R0051]

# Key facts

### Purpose and triggers
- Converts a non-convergent Newton procedure into a convergent one by scaling the velocity increment. [^R0578]
- Needed when the trial solution is far from the actual solution, such as when deformation changes from stretching to drawing or a new contact region appears. [^R0578]

### Procedure
- Evaluates gamma values of 0.1, 0.2, ..., 1.0 and selects the one minimising the residual force, without solving the stiffness equation again. [^R0578]
- The residual-minimising gamma can lie anywhere in (0,1). [^R0578]
- If convergence is not reached after a set number of iterations, the time step is halved. [^R0578]
- The damping parameter is chosen so the internal force becomes orthogonal to the search direction, i.e. the potential energy is minimised along the increment. [^R0051]

### Rigid-plastic case
- The rigid-plastic potential is discontinuous, so the minimiser usually lies on a jump; bisection is used to locate it. [^R0051]
- If no sign change occurs, the damping is set to 1. [^R0051]

# Equations
- Newton correction with relaxation factor: $u^i = u^{i-1} + \gamma\, \delta u^i$, with $0 \le \gamma \le 1$, where $u^i$ is the displacement at iteration $i$, $\delta u^i$ is the Newton increment and $\gamma$ is the relaxation factor. [^R0578]
- Line search condition: $R(\eta)=\Delta\mathbf{u}^T T(\mathbf{u}^k+\eta\Delta\mathbf{u})=0$, where $\eta$ is the damping factor, $\Delta\mathbf{u}$ the advance direction and $T$ the internal force vector; the internal force is orthogonal to the advance direction. [^R0051]

# Practical guidance
- Apply a line search when the trial solution is far from the solution, such as after a change from stretching to drawing or the appearance of a new contact region. [^R0578][^R0051]
- Halve the time step if convergence is not reached after the set number of iterations. [^R0578]

# Related concepts

- [newton-raphson method](/process_design_simulation/newton-raphson-method.md)
- [consistent full set algorithm](/process_design_simulation/consistent-full-set-algorithm.md)

[^R0051]: Limit state analysis: Adaptive finite element upper and lower bound approach to the evaluation of the limit load of a Von Mises rigid-plastic material body in plane stress (2005), p. 75, 88
[^R0578]: Chapter 11: sheetforming analysis - in Metal Forming Analysis (R.H. Wagoner, J.-L. Chenot) (2001), p. 31, 32, 33
