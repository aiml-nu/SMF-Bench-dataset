---
type: Property
title: mobile dislocation density
description: Density of dislocations free to glide and move, which controls yield strength and hardening in deforming metals.
tags:
- dislocation density
- mobile dislocations
- hardening
- yield strength
- strain aging
- ferrite
sources:
- id: R0003
  resource: /references/R0003.md
  title: Developing a physics-based model within a crystal plasticity finite element framework to analyze texture evolution and deformation heterogeneity in dual-phase steel materials
- id: R0284
  resource: /references/R0284.md
  title: Predicting the effect of strain path on the strain aging behaviour of Ultra-low carbon steel
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Mobile dislocation density is the density of dislocations that are free to glide and move under applied stress. It depends on geometrically necessary dislocation density and effective shear stress, and it is the quantity that controls yield strength after aging. During deformation it evolves toward a saturation value.

# Key facts

### Dependence and activation
- Mobile dislocation density of a slip system depends on geometrically necessary dislocation density and effective shear stress; the slip system is activated when resolved shear stress is sufficient. [^R0003]
- Mobile dislocation density increases with geometrically necessary dislocations and drives hardening of ferrite. [^R0003]

### Loading mode
- Under compression, mobile dislocation density in ferrite grows faster than under tension because of the higher stress needed to activate slip systems. [^R0003]

### Aging and strain path change
- Strain aging increases yield strength mainly by reducing mobile dislocation density; the reduction is captured in the model by a small initial value. [^R0284]
- Following a strain path change, many previously active dislocations become inactive, so mobile dislocation density is set below saturation (about 0.01 of saturation) before reloading. [^R0284]

# Equations
- $\frac{d\tilde\rho_m}{d\epsilon} = \eta(1-\tilde\rho_m)$ [^R0284], where $\tilde\rho_m = \rho_m/\rho_m^{sat}$ is the normalised mobile dislocation density, $\epsilon$ is strain, and $\eta$ is the generation rate (value 5 in the source model).

# Practical guidance
- Strain aging is reported to lower mobile dislocation density and therefore yield strength in the modelled case. [^R0284]

# Related concepts

- [geometrically necessary dislocation](/hardening_microstructure/geometrically-necessary-dislocation.md)
- [orowan equation](/plasticity/orowan-equation.md)
- [work hardening](/hardening_microstructure/work-hardening.md)
- [strain aging](/hardening_microstructure/strain-aging.md)
- [flow stress dislocation model](/hardening_microstructure/flow-stress-dislocation-model.md)

[^R0003]: Developing a physics-based model within a crystal plasticity finite element framework to analyze texture evolution and deformation heterogeneity in dual-phase steel materials (2023), p. 87, 110
[^R0284]: Predicting the effect of strain path on the strain aging behaviour of Ultra-low carbon steel (2022), p. 1, 14, 17, 18, 19, 20
