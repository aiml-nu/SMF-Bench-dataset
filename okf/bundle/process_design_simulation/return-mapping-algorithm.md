---
type: Operation
title: return mapping algorithm
description: Numerical stress update procedure for elastoplastic constitutive models that predicts an elastic trial stress and corrects it back onto the yield surface, typically via an implicit backward Euler scheme solved by Newton-Raphson.
tags:
- plasticity
- stress update
- backward euler
- newton-raphson
- yield surface
- constitutive model
sources:
- id: R0016
  resource: /references/R0016.md
  title: Microstructural-informed plasticity with reinforcement learning guided data exploration
- id: R0043
  resource: /references/R0043.md
  title: Development of a Generalized Yield Surface for Isotropic, Pressure-Insensitive Metal Plasticity With Differing Tension, Compression, and Shear Yield Strengths
- id: R0049
  resource: /references/R0049.md
  title: Some applications of Burzynski yield condition in metal plasticity
- id: R0288
  resource: /references/R0288.md
  title: Investigation of advanced strain-path dependent material models for sheet metal forming simulations
- id: R0302
  resource: /references/R0302.md
  title: 'Strain path dependency in sheet metal: Experiments and models'
- id: R0385
  resource: /references/R0385.md
  title: Analysis of Side-Wall Wrinkling in Deep Drawing Processes
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
The return mapping algorithm is a numerical stress update procedure for elastoplastic constitutive models. It computes an elastic trial stress and, if the state is plastic, maps that trial stress back onto the yield surface. It is used to integrate elastoplastic equations at finite element quadrature points. [^R0288][^R0385][^R0302]

# Key facts

### Procedure
- The algorithm performs an elastic prediction, checks the yield criterion, and if the state is plastic solves the corrector equations by Newton-Raphson, then computes a consistent tangent modulus for the equilibrium iteration. [^R0288]
- If the trial elastic stress is below the current yield stress, deformation is elastic; otherwise a plastic corrector gives the new stress state. [^R0385]
- The incremental integration is strain driven and performed locally at each quadrature point, updating both stress and state variables. [^R0049]
- The scheme is fully implicit backward Euler in the source describing it as fully implicit [^R0302][^R0288]; a separate source describes a semi-implicit backward Euler form, implicit in the plasticity parameter but explicit in flow direction, for the GYS model in LS-DYNA. [^R0043]

### Solution of the corrector
- The return mapping solves three residual equations for stress, back stress and equivalent plastic strain using the Euler-backward procedure and Newton-Raphson iteration, which converges quadratically near the solution. [^R0302]
- The Jacobian is symmetric only when linear hardening is assumed (Al equal to 0); otherwise one entry is non-symmetric. [^R0302]
- For the GYS model, the nonlinear scalar equation for the plastic multiplier is solved with a secant method bounded by an initial guess of zero and a perfect plasticity estimate, with convergence tolerance of 1e-6. [^R0043]

### Consistent tangent
- A consistent tangent operator is derived by enforcing the consistency condition at the end of the step, preserving quadratic asymptotic convergence of Newton's method; no matrix inversion is needed. [^R0049]

### Return direction
- For the GYS model, the yield surface is not spherical in deviatoric stress space when tension-compression asymmetry or a shear to tension ratio other than 1/sqrt(3) is present, so the return is coaxial with the trial deviatoric stress rather than radial. [^R0043]
- The radial return form is cited for isotropic models. [^R0049]

### Implementations and scope
- The algorithm was implemented in ABAQUS/Standard via a user subroutine UMAT. [^R0049]
- In a neural-network elastoplasticity framework, two networks represent the hyperelastic energy and the yield function, combined through the return mapping algorithm so that elastic and plastic behaviour are decomposed. [^R0016]
- The return mapping algorithm is currently generalisable for isotropic pressure-dependent models. [^R0016]

# Equations
- Radial return stress update: $\sigma^{(n+1)}=\sigma^{trial}_{(n+1)}-K\Delta\epsilon^p_1-2G\Delta\epsilon^q n^{trial}$, where $K$ is the bulk modulus, $G$ the shear modulus, $\Delta\epsilon^p$ the plastic volumetric increment, $\Delta\epsilon^q$ the equivalent plastic increment and $n$ the unit deviatoric normal. [^R0049]
- Elastic step test: $F(\sigma^{try}_{n+1}) < 0 \Rightarrow$ elastic step; otherwise a plastic corrector is required. [^R0288]
- Plastic corrector (source form approximate, garbled): $\sigma^{new}=\sigma^{trial}-\Delta\lambda\,2\mu\,\mathbf{n}$, where $\Delta\lambda$ is the plastic multiplier increment, $\mu$ the shear modulus and $\mathbf{n}$ the flow direction. [^R0385]
- Secant iteration for the plastic multiplier: $\Delta\lambda_{k+1}=\Delta\lambda_k-\frac{f(\Delta\lambda_k)(\Delta\lambda_k-\Delta\lambda_{k-1})}{f(\Delta\lambda_k)-f(\Delta\lambda_{k-1})}$, where $f$ is the yield function residual at the updated stress. [^R0043]

# Practical guidance
- Use a consistent tangent operator derived from the consistency condition to retain quadratic Newton convergence in the global equilibrium iteration; no matrix inversion is needed. [^R0049]
- For the GYS model, bound the secant iteration with an initial guess of zero and a perfect plasticity estimate, using a convergence tolerance of 1e-6. [^R0043]

# Related concepts

- [yield surface](/plasticity/yield-surface.md)
- [elastic-plastic decomposition](/plasticity/elastic-plastic-decomposition.md)
- [Kuhn-Tucker conditions](/plasticity/kuhn-tucker-conditions.md)
- [plastic multiplier](/plasticity/plastic-multiplier.md)
- [adiabatic heating](/rate_temperature/adiabatic-heating.md)
- [paraboloid yield surface](/plasticity/paraboloid-yield-surface.md)
- [finite element method](/process_design_simulation/finite-element-method.md)
- [consistent tangent modulus](/process_design_simulation/consistent-tangent-modulus.md)
- [chaboche model](/hardening_microstructure/chaboche-model.md)
- [kinematic hardening](/hardening_microstructure/kinematic-hardening.md)
- [isotropic hardening](/hardening_microstructure/isotropic-hardening.md)
- [consistent stiffness matrix](/process_design_simulation/consistent-stiffness-matrix.md)

[^R0016]: Microstructural-informed plasticity with reinforcement learning guided data exploration (2021), p. 5, 10
[^R0043]: Development of a Generalized Yield Surface for Isotropic, Pressure-Insensitive Metal Plasticity With Differing Tension, Compression, and Shear Yield Strengths (2020), p. 93, 96, 98, 99
[^R0049]: Some applications of Burzynski yield condition in metal plasticity (2011), p. 2, 3, 4, 5
[^R0288]: Investigation of advanced strain-path dependent material models for sheet metal forming simulations (2007), p. 39
[^R0302]: Strain path dependency in sheet metal: Experiments and models (2009), p. 91, 92
[^R0385]: Analysis of Side-Wall Wrinkling in Deep Drawing Processes (2022), p. 4
