---
type: Model
title: dislocation density hardening
description: Dislocation density hardening describes how statistically stored edge and screw dislocation densities on each slip system evolve with plastic straining, combining multiplication, dipole formation and annihilation terms.
tags:
- dislocation density
- hardening
- slip systems
- plasticity
- annihilation
- recovery
sources:
- id: R0003
  resource: /references/R0003.md
  title: Developing a physics-based model within a crystal plasticity finite element framework to analyze texture evolution and deformation heterogeneity in dual-phase steel materials
- id: R0435
  resource: /references/R0435.md
  title: 'Investigation of deformation and failure features in hot stamping of AA6082: Experimentation and modelling'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Dislocation density hardening models the work hardening of a material through the evolution of statistically stored edge and screw dislocation densities on each slip system. The evolution law combines mean-free-path multiplication, dipole formation, climb annihilation and cross-slip annihilation. In a related formulation, hardening is expressed through a normalised dislocation density that evolves with plastic straining and recovery or recrystallisation.

# Key facts

### Edge dislocation density
- Edge density increases by a mean-free-path term proportional to the square root of the density divided by the Burgers vector, times the slip increment[^R0003]
- Climb annihilation reduces edge density in proportion to the square of the density and the absolute normal stress, with an effective climb diffusivity that depends on temperature through an Arrhenius term[^R0003]
- Dipole formation immobilises mobile dislocations at a rate proportional to the mobile density divided by the effective shear stress[^R0003]
- Total edge-density rate is symmetrised by taking half of the sum over positive and negative slip directions[^R0003]

### Screw dislocation density
- Screw dislocation annihilation by cross-slip is controlled by a stress-dependent activation energy and a sinh-type probability, reducing density in proportion to the square root of the density[^R0003]

### Normalised density
- The hardening term is a function of normalised dislocation density, which ranges from 0 in the initial state to 1 at the saturated network state[^R0435]
- Dislocation density and plastic strain are coupled in the model, so each affects the other[^R0435]

# Equations
- Mean-free-path hardening rate: $\dot{\rho}_{1}=c_4\frac{\sqrt{\rho}}{b}\dot{\gamma}$, where $\rho$ is the slip-system dislocation density, $b$ the Burgers vector, $c_4$ a constant and $\dot{\gamma}$ the shear rate[^R0003]
- Climb annihilation rate: $\dot{\rho}_{3}=-m_4 D_{eff}\rho^2|\sigma|\dot{\gamma}$, where $D_{eff}$ is an effective diffusivity, $\sigma$ the normal stress and $m_4$ a constant[^R0003]
- Normalised dislocation density: $\rho = (\rho - \rho_0)/(\rho_{max} - \rho_0)$, where $\rho$ on the right is the current density, $\rho_0$ the initial density and $\rho_{max}$ the saturated value[^R0435]

# Practical guidance
- Note that the notes give the normalised form with the same symbol on both sides of the equation, so the left-hand side should be read as the normalised variable

# Related concepts

- [slip system](/plasticity/slip-system.md)
- [critical resolved shear stress](/plasticity/critical-resolved-shear-stress.md)
- [hardening](/hardening_microstructure/hardening.md)
- [cross slip](/hardening_microstructure/cross-slip.md)
- [viscoplasticity](/rate_temperature/viscoplasticity.md)

[^R0003]: Developing a physics-based model within a crystal plasticity finite element framework to analyze texture evolution and deformation heterogeneity in dual-phase steel materials (2023), p. 204, 205
[^R0435]: Investigation of deformation and failure features in hot stamping of AA6082: Experimentation and modelling (2012), p. 8
