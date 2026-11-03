---
type: Equation
title: hall-petch relation
description: Empirical relation stating that yield and flow stress increase as grain size decreases, typically with inverse square root dependence on grain size.
tags:
- grain size
- yield strength
- strengthening
- metallurgy
- flow stress
- hall-petch
aliases:
- Hall-Petch relation
- hall petch relation
sources:
- id: R0007
  resource: /references/R0007.md
  title: Some elements of microstructural mechanics
- id: R0009
  resource: /references/R0009.md
  title: Microstructure-texture-micro-strain evolution during tensile deformation of alpha+beta titanium alloy using in-situ Synchrotron X-ray diffraction and CPFEM simulation
- id: R0017
  resource: /references/R0017.md
  title: Microstructural Modelling of Dual-Phase Steels through Polycrystalline Plasticity at RVE Level
- id: R0050
  resource: /references/R0050.md
  title: 'Failure of Metals I: Brittle and Ductile Fracture'
- id: R0371
  resource: /references/R0371.md
  title: Strain Hardening in Aerospace Alloys
- id: R0373
  resource: /references/R0373.md
  title: Phase Transformation and Strain Hardening Mechanisms in Advanced Engineering Steels
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
The Hall-Petch relation is a macroscopic metallurgical correlation linking yield strength and flow stress to grain size. It states that yield strength increases as grain size decreases, with a d^-1/2 dependence. It describes the macroscopic response only and cannot be applied directly inside a single grain.

# Key facts

### Dependence on grain size
- Yield strength increases as grain size decreases [^R0373][^R0017][^R0050][^R0007].
- The dependence follows d^-1/2 (inverse square root of grain size) [^R0050].
- As grain size decreases, yield and flow stresses increase without a corresponding rise in strain hardening, and ductility usually decreases [^R0371].

### Role of friction stress
- The lattice friction stress sigma_i depends on temperature [^R0050].
- Increasing sigma_i without raising the strain hardening rate lowers the true strain at instability, as expected from the Considere criterion [^R0371].
- Uniform strain at instability is controlled by sigma_i together with the strain hardening rate [^R0371].

### Scope and application
- The relation is valid for macroscopic response only and cannot be used directly inside a grain to assign a length scale to local strain maps [^R0007].
- It has been invoked to interpret the increase in dislocation density of ultrafine beta grains with smaller micro-strain increase [^R0009].

# Equations
- $\sigma_y = \sigma_i + k_y d^{-1/2}$, where $\sigma_y$ is the yield strength, $\sigma_i$ is the lattice friction stress, $k_y$ is the Hall-Petch coefficient, and $d$ is the grain size [^R0050].

# Practical guidance
- Use the relation only for macroscopic properties, not for local deformation within a single grain [^R0007].

# Related concepts

- [grain size](/hardening_microstructure/grain-size.md)
- [lattice curvature](/hardening_microstructure/lattice-curvature.md)
- [grain boundary](/hardening_microstructure/grain-boundary.md)
- [dislocation density](/hardening_microstructure/dislocation-density.md)
- [ferrite grain size](/hardening_microstructure/ferrite-grain-size.md)
- [cleavage stress](/formability_failure/cleavage-stress.md)
- [strain hardening](/hardening_microstructure/strain-hardening.md)
- [plastic instability](/formability_failure/plastic-instability.md)
- [grain refinement hardening](/hardening_microstructure/grain-refinement-hardening.md)

[^R0007]: Some elements of microstructural mechanics (2003), p. 10
[^R0009]: Microstructure-texture-micro-strain evolution during tensile deformation of alpha+beta titanium alloy using in-situ Synchrotron X-ray diffraction and CPFEM simulation (2022), p. 5
[^R0017]: Microstructural Modelling of Dual-Phase Steels through Polycrystalline Plasticity at RVE Level (2019), p. 24
[^R0050]: Failure of Metals I: Brittle and Ductile Fracture (2016), p. 8
[^R0371]: Strain Hardening in Aerospace Alloys (2015), p. 4
[^R0373]: Phase Transformation and Strain Hardening Mechanisms in Advanced Engineering Steels (2021), p. 14
