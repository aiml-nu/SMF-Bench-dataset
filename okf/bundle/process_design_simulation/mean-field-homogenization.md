---
type: Model
title: mean field homogenization
description: Mean field homogenization treats grains or phases as inclusions in a matrix to obtain effective polycrystal responses from grain-level behaviour via scale transition rules.
tags:
- homogenization
- polycrystal
- mean field
- self-consistent
- taylor model
- texture
aliases:
- mean-field homogenisation
sources:
- id: R0007
  resource: /references/R0007.md
  title: Some elements of microstructural mechanics
- id: R0094
  resource: /references/R0094.md
  title: 'Microstructure-based Description of the Deformation of Metals: Theory and Application'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Mean field homogenization is a family of scale transition models that relate grain-level (or phase-level) responses to macroscopic polycrystal behaviour. Grains or phases are treated as inclusions embedded in a matrix representing the effective medium. Classical schemes include Reuss, Voigt, Taylor, self-consistent (Berveiller-Zaoui) and Mori-Tanaka approaches.[^R0094][^R0007]

# Key facts

### Basic assumptions
- Uniform stress (Reuss) and uniform deformation gradient (Voigt) are the basic mean-field assumptions.[^R0094]
- The Taylor model corresponds to the uniform strain assumption for plasticity.[^R0094]

### Nonlinear behaviour
- Extending mean-field schemes from linear to nonlinear behaviour is difficult because stiffness is inhomogeneous within a phase; secant and tangent moduli are used.[^R0094]
- The Berveiller-Zaoui type relation links local and overall stress with plastic strain, and local stress reduces as local plastic strain increases.[^R0007]

### Applications and limitations
- The viscoplastic self-consistent approach (VPSC) has been applied successfully to texture evolution in zirconium alloys, TWIP steels and tungsten.[^R0094]
- Mean field models give a lower dispersion of grain stress and strain than full finite element results.[^R0007]
- Mean field models cannot capture intragranular fields.[^R0007]

# Equations
- Scale transition rule: $\sigma_g = \sigma^* + \mu\, a\,(E^p - \varepsilon^p_g)$, where $\sigma_g$ is grain stress, $\sigma^*$ is macroscopic stress, $\mu$ is shear modulus, $a$ is accommodation factor, $E^p$ is overall plastic strain and $\varepsilon^p_g$ is grain plastic strain.[^R0007]

# Practical guidance
- For nonlinear (plastic) behaviour, use secant or tangent moduli to handle inhomogeneous stiffness within a phase.[^R0094]

# Related concepts

- [representative volume element](/process_design_simulation/representative-volume-element.md)
- [crystal plasticity](/plasticity/crystal-plasticity.md)
- [taylor model](/plasticity/taylor-model.md)
- [grain cluster model](/process_design_simulation/grain-cluster-model.md)
- [texture](/hardening_microstructure/texture.md)

[^R0007]: Some elements of microstructural mechanics (2003), p. 19, 20
[^R0094]: Microstructure-based Description of the Deformation of Metals: Theory and Application (2011), p. 7, 8
