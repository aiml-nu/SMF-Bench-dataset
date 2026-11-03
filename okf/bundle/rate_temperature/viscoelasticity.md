---
type: Phenomenon
title: viscoelasticity
description: Viscoelasticity is a time-dependent material response modelled with spring and dashpot branches in parallel with an elastic element, making the problem non-stationary.
tags:
- viscoelasticity
- time-dependent
- creep
- relaxation time
- material model
- temperature shift
sources:
- id: R0077
  resource: /references/R0077.md
  title: Structural Mechanics Module User's Guide
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Viscoelasticity is a time-dependent material response, grouped with creep and viscoplasticity, in which inertial effects can often be ignored. It is modelled linearly by generalized Maxwell, standard linear solid, or Kelvin-Voigt models built from spring and dashpot branches in parallel with a linear elastic material. Because the material model depends explicitly on time, the structural problem is non-stationary and requires a time-domain solution.

# Key facts

### Time dependence and solver
- Viscoelasticity, creep and viscoplasticity are time-dependent phenomena where inertial effects can often be ignored, allowing solver settings to be modified for speed. [^R0077]
- Viscoelasticity and creep introduce explicit time dependence in the material model, so the problem cannot be stationary. [^R0077]
- Viscoelastic and creep responses involve first-order time derivatives, whereas inertial forces involve second-order derivatives. [^R0077]

### Model structure
- Generalized Maxwell, standard linear solid, and Kelvin-Voigt viscoelastic models are linear and consist of one or more branches of spring and dashpot in parallel with a linear elastic material. [^R0077]
- Each viscoelastic branch requires a shear modulus and a relaxation time (or viscosity). [^R0077]
- Viscoelastic auxiliary degrees of freedom are local to the element and can be stored at Gauss points or as discontinuous Lagrange data. [^R0077]
- Default standard linear solid parameters are relaxation time 3000 s, dashpot viscosity 6e13 Pa s and spring shear modulus 2e10 Pa. [^R0077]

### Temperature dependence
- Viscoelastic properties depend strongly on temperature; for thermorheologically simple materials a temperature change is equivalent to a change in time scale, modifying the relaxation time to a_T(T) times tau_m. [^R0077]
- The default shift function is None (unity). Williams-Landel-Ferry uses default reference temperature 293.15 K, C1 of 17.44 and C2 of 51.6 K. Arrhenius uses reference temperature and activation energy. [^R0077]

### Discretisation
- Discontinuous Lagrange shape functions use one order less than the displacement field, adding fewer extra degrees of freedom than Gauss point data with similar accuracy. [^R0077]

# Equations
- Shifted relaxation time of branch m: $a_T(T)\,\tau_m$, where $a_T$ is the temperature shift function and $\tau_m$ is the relaxation time of branch $m$. [^R0077]

# Practical guidance
- Where inertia is negligible for viscoelastic, creep or viscoplastic problems, solver settings can be modified for speed. [^R0077]

# Related concepts

- [linear elastic material](/plasticity/linear-elastic-material.md)
- [creep](/rate_temperature/creep.md)
- [quasi-static analysis](/process_design_simulation/quasi-static-analysis.md)
- [mixed formulation](/process_design_simulation/mixed-formulation.md)
- [time domain analysis](/process_design_simulation/time-domain-analysis.md)
- [stationary analysis](/process_design_simulation/stationary-analysis.md)

[^R0077]: Structural Mechanics Module User's Guide (2017), p. 35, 40, 41, 63, 64, 93, 192, 452, 453, 454
