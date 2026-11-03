---
type: Operation
title: newton-raphson method
description: Iterative Newton-Raphson solver for nonlinear equilibrium and return-mapping problems, using a residual-derivative tangent with line search or scale-back safeguards.
tags:
- newton-raphson
- nonlinear solver
- tangent stiffness
- line search
- upper bound
- return mapping
aliases:
- newton raphson method
sources:
- id: R0003
  resource: /references/R0003.md
  title: Developing a physics-based model within a crystal plasticity finite element framework to analyze texture evolution and deformation heterogeneity in dual-phase steel materials
- id: R0051
  resource: /references/R0051.md
  title: 'Limit state analysis: Adaptive finite element upper and lower bound approach to the evaluation of the limit load of a Von Mises rigid-plastic material body in plane stress'
- id: R0322
  resource: /references/R0322.md
  title: 'Sheet Metal Forming Processes: Constitutive Modelling and Numerical Simulation (front matter and part of Chapter 1)'
- id: R0553
  resource: /references/R0553.md
  title: 'Chapter 3: finite elements for large deformation - in Metal Forming Analysis (R.H. Wagoner, J.-L. Chenot)'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
The Newton-Raphson method is an iterative solver for nonlinear equations arising in finite element and return-mapping problems. At each iteration it linearises the residual using a tangent (stiffness or residual-derivative) matrix and updates the solution until a convergence criterion is met. It is used for the plastic deformation gradient, the flow stress in the inner loop, and the nonlinear equilibrium of upper bound limit-analysis problems [^R0003][^R0051][^R0322].

# Key facts

### Formulation and tangent
- Nonlinear FE equilibrium equations are commonly solved with Newton-Raphson, which requires linearisation about the last solution [^R0322].
- At each iteration the update is found by solving the linear system with the tangent stiffness matrix K = dR/dV applied to the residual [^R0553].
- The tangent stiffness matrix is the sum of material, geometric and initial stress stiffness matrices [^R0322].
- The Newton tangent stiffness is the linearisation of the internal force vector; for the homogeneous rigid-plastic problem it is singular, so one nodal velocity component is fixed to make it nonsingular [^R0051].

### Initial guess
- Starting from an elastic displacement field as initial guess gives a shorter convergence path than the analytical initial velocity expression [^R0051].

### Convergence and safeguards
- Termination in the upper bound problem uses a relative residual error, a relative multiplier error and a maximum iteration count as a safety net; both relative errors must meet the same tolerance [^R0051].
- A line search keeps the step factor below 1 during the first iterations, preventing divergence; once the factor reaches 1 the iteration enters a smooth convergent region [^R0051].
- A line search with a damping parameter in [0,1] picks the velocity increment that minimises potential energy along the search direction; a bisection root-finder is used because the resulting function is discontinuous [^R0051].
- Due to the treatment used to make the singular tangent matrix invertible, the observed convergence was linear rather than the quadratic rate expected for Newton's method [^R0051].
- When the initial guess is too far from the solution the method may diverge; a subincrementation factor gamma (1, 1/2, 1/4, ...) is then applied to the update until the residual norm decreases [^R0553].
- In the inner loop of the return mapping, the iteration stops when the residual norm is below a tolerance; if the residual norm increases between iterations, the guess is relaxed toward the previous value by a factor (scale-back) [^R0003].
- The outer loop updates slip-system hardening until the relative maximum change of SSD density is below an outer tolerance, with a maximum iteration count; non-convergence triggers a quit with diagnostic output [^R0003].

### Comparison and examples
- A secant method using a material secant matrix converges more slowly than Newton-Raphson and requires more iterations [^R0051].
- In a nonlinear elastic rod example, one Newton-Raphson iteration from the linear solution changed the displacement by about 6 percent [^R0553].

# Equations
- Newton-Raphson update: $V^{(r)} = V^{(r-1)} + \Delta V^{(r)}$ with $\Delta V^{(r)} = -[K^{(r-1)}]^{-1} R^{(r-1)}$, where $K$ is the tangent stiffness matrix and $R$ the residual vector [^R0553].
- Incremental equilibrium: $K_k\,\Delta u = \lambda^{k+1}F - T(u^k)$, where $K_k$ is the tangent stiffness, $\Delta u$ the velocity increment, $\lambda$ the load multiplier, $F$ the external force vector and $T$ the internal force vector [^R0051].
- Tangent stiffness decomposition: $[K_T]=[K_M]+[K_G]+[K_S]$, where $K_M$ is material, $K_G$ geometric and $K_S$ initial stress stiffness [^R0322].
- Newton update of equivalent stress in the J2 (martensite) return mapping: $\sigma \leftarrow \sigma - \frac{R_1}{1+\Delta t\,3G\,\partial\dot{\varepsilon}/\partial\sigma}$, where $R_1$ is the residual, $G$ the shear modulus and $\Delta t$ the time step [^R0003].

# Practical guidance
- Start the iteration from an elastic displacement field rather than the analytical initial velocity expression, which gave a shorter convergence path [^R0051].
- Fix one nodal velocity component when the tangent is singular for the homogeneous rigid-plastic problem [^R0051].
- Apply a line search or subincrementation factor (1, 1/2, 1/4, ...) when the initial guess is far from the solution or the method diverges [^R0051][^R0553].
- Use scale-back of the guess when the residual norm increases between inner-loop iterations [^R0003].

# Related concepts

- [upper bound theorem](/process_design_simulation/upper-bound-theorem.md)
- [line search](/process_design_simulation/line-search.md)
- [crystal plasticity finite element method](/process_design_simulation/crystal-plasticity-finite-element-method.md)
- [jacobian consistent tangent](/process_design_simulation/jacobian-consistent-tangent.md)
- [strain-rate offset](/rate_temperature/strain-rate-offset.md)
- [limit load multiplier](/process_design_simulation/limit-load-multiplier.md)
- [plastic tangent matrix](/plasticity/plastic-tangent-matrix.md)
- [finite element method](/process_design_simulation/finite-element-method.md)
- [tangent stiffness matrix](/process_design_simulation/tangent-stiffness-matrix.md)
- [gaussian elimination](/process_design_simulation/gaussian-elimination.md)
- [cholesky decomposition](/process_design_simulation/cholesky-decomposition.md)

[^R0003]: Developing a physics-based model within a crystal plasticity finite element framework to analyze texture evolution and deformation heterogeneity in dual-phase steel materials (2023), p. 169, 170, 173, 187
[^R0051]: Limit state analysis: Adaptive finite element upper and lower bound approach to the evaluation of the limit load of a Von Mises rigid-plastic material body in plane stress (2005), p. 60, 71, 73, 74, 75, 80, 87, 88, 117, 119, 120, 125, 127, 128
[^R0322]: Sheet Metal Forming Processes: Constitutive Modelling and Numerical Simulation (front matter and part of Chapter 1) (2010), p. 27, 28
[^R0553]: Chapter 3: finite elements for large deformation - in Metal Forming Analysis (R.H. Wagoner, J.-L. Chenot) (2001), p. 16, 17, 28
