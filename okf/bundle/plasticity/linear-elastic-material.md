---
type: Model
title: linear elastic material
description: Hooke's-law elastic material model defining stress from elastic strain through stiffness moduli and density, covering isotropic, orthotropic and anisotropic cases.
tags:
- elasticity
- hooke's law
- isotropic
- anisotropic
- lamé parameters
- wave speed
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
The linear elastic material is the default solid material model in structural mechanics simulations. It relates stress to elastic strain through Hooke's law, using a fourth order elasticity tensor. Isotropic, orthotropic and anisotropic variants are available, defined by stiffness moduli and density. [^R0077]

# Key facts

### Parameter count
- For isotropic linear elasticity two parameters are sufficient to describe the material behaviour. [^R0077]
- The number of independent parameters increases to at most 21 for fully anisotropic materials in 3D. [^R0077]
- Orthotropic materials need nine independent constants (three moduli, three Poisson ratios, three shear moduli); the remaining Poisson ratios are deduced from symmetry of D and compliance. [^R0077]
- Constitutive matrices are symmetric by definition, so only the upper triangle needs to be entered. [^R0077]

### Isotropic input options
- Isotropic elastic properties can be specified as any pair of Young's modulus and Poisson's ratio, Young's and shear modulus, bulk and shear modulus, Lamé parameters, or pressure-wave and shear-wave speeds. [^R0077]

### Stress and strain
- The stress equals the elasticity tensor C contracted with the elastic strain, where elastic strain is total strain minus inelastic strain. [^R0077]
- For an isotropic material the elasticity matrix is expressed with Young's modulus E and Poisson's ratio nu, or equivalently Lamé parameters lambda and mu. [^R0077]

### Density
- Density is needed for dynamic analysis, for wave-speed based data, and for mass forces from gravity or rotating frames. [^R0077]

### Default status
- The default material in the Solid Mechanics interface is a linear elastic material. [^R0077]

# Equations
- Hooke's law with extra stress: $\sigma = C : \varepsilon_{el} + \sigma_{ex}$, where $\sigma$ is stress, $C$ is the elasticity tensor, $\varepsilon_{el}$ is elastic strain and $\sigma_{ex}$ is extra stress. [^R0077]
- Lamé parameters: $\lambda=\frac{E\nu}{(1+\nu)(1-2\nu)}$, $\mu=G=\frac{E}{2(1+\nu)}$, where $E$ is Young's modulus, $\nu$ is Poisson's ratio, $G$ is shear modulus and $\mu$ equals $G$. [^R0077]
- Young's modulus from bulk and shear moduli: $E = \frac{9KG}{3K+G}$, where $K$ is bulk modulus and $G$ is shear modulus. [^R0077]
- Poisson's ratio from bulk and shear moduli: $\nu = \frac{3K-2G}{2(3K+G)}$. [^R0077]
- Pressure-wave speed: $c_p = \sqrt{\frac{\lambda+2\mu}{\rho}}$, where $\rho$ is density. [^R0077]
- Shear-wave speed: $c_s = \sqrt{\frac{\mu}{\rho}}$. [^R0077]

# Practical guidance
- For nearly incompressible materials, using only displacement degrees of freedom can give a numerically ill-posed problem, so a mixed formulation with pressure as extra unknown can be selected. [^R0077]

# Related concepts

- [poisson's ratio](/plasticity/poisson-s-ratio.md)
- [mixed formulation](/process_design_simulation/mixed-formulation.md)
- [viscoelasticity](/rate_temperature/viscoelasticity.md)
- [plane stress](/plasticity/plane-stress.md)
- [hyperelastic material](/plasticity/hyperelastic-material.md)
- [nonlinear elastic material](/plasticity/nonlinear-elastic-material.md)
- [geometric nonlinearity](/process_design_simulation/geometric-nonlinearity.md)
- [green-lagrange strain](/plasticity/green-lagrange-strain.md)
- [engineering strain](/plasticity/engineering-strain.md)
- [initial stress and strain](/process_design_simulation/initial-stress-and-strain.md)

[^R0077]: Structural Mechanics Module User's Guide (2017), p. 92, 94, 236, 237, 238, 239, 240, 422, 432, 433, 434
