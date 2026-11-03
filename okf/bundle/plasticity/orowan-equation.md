---
type: Equation
title: orowan equation
description: The Orowan equation relates plastic shear strain rate to mobile dislocation density, Burgers vector and average dislocation velocity.
tags:
- orowan equation
- dislocations
- plasticity
- strain rate
- slip systems
- constitutive modelling
aliases:
- Orowan equation
sources:
- id: R0003
  resource: /references/R0003.md
  title: Developing a physics-based model within a crystal plasticity finite element framework to analyze texture evolution and deformation heterogeneity in dual-phase steel materials
- id: R0011
  resource: /references/R0011.md
  title: Intermittent Plasticity in the Presence of Complex Microstructures
- id: R0094
  resource: /references/R0094.md
  title: 'Microstructure-based Description of the Deformation of Metals: Theory and Application'
- id: R0407
  resource: /references/R0407.md
  title: Multiscale Modelling in Sheet Metal Forming (ed. D. Banabic)
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
The Orowan equation relates the plastic shear strain rate to the density of mobile dislocations, the Burgers vector and the average dislocation glide velocity. It is applied per slip system and links the macroscopic shear rate to the microscopic dislocation motion. In constitutive models it couples the shear rate on each glide system to the density of mobile dislocations carrying that shear.

# Key facts

### Core relation
- The shear rate on each slip system is the product of mobile dislocation density, Burgers vector and average glide velocity [^R0003]
- The Orowan equation links strain rate, dislocation density and average dislocation velocity, showing mobile dislocations form a dynamic system [^R0011]
- In dislocation-density based constitutive models, the shear rate on each glide system is coupled via the Orowan equation to the density of mobile dislocations that carry this shear rate [^R0094]
- The Orowan law controls slip rate in the proposed model and depends on both dislocation velocity and mobile dislocation density [^R0003]

### Average glide velocity
- Average glide velocity combines viscous drag and thermal activation velocities as a harmonic-type sum of reciprocals [^R0003]

### Dynamic strain ageing
- The waiting time of dislocations at obstacles is derived from the Orowan relation, with the strain produced per obstacle jump depending on dislocation densities [^R0407]

# Equations

- Shear rate on slip system $\alpha$: $\dot\gamma^\alpha=\rho_m^\alpha b v^\alpha$, where $\dot\gamma^\alpha$ is the plastic shear rate, $\rho_m^\alpha$ the mobile dislocation density, $b$ the Burgers vector magnitude and $v^\alpha$ the average glide velocity [^R0003][^R0094]
- Generic form: $\dot{\gamma} = \rho b \bar{v}$, where $\rho$ is mobile dislocation density and $\bar{v}$ the average dislocation velocity [^R0011]
- Average glide velocity: $\frac{1}{v^\alpha}=\frac{1}{v^\alpha_{dr}}+\frac{1}{v^\alpha_{th}}$, where $v_{dr}$ is the drag-limited velocity and $v_{th}$ the thermally activated velocity [^R0003]
- Dislocation waiting time: $t_w = \frac{\rho_m b l}{\dot{\varepsilon}^p} = \frac{\rho_m b \sqrt{\rho_i}}{\dot{\varepsilon}^p} = \frac{X}{\dot{\varepsilon}^p}$, where $t_w$ is the waiting time, $\rho_m$ and $\rho_i$ the mobile and immobile dislocation densities, $b$ the Burgers vector length, $l$ the effective obstacle spacing and $X$ the strain produced by mobile dislocations per obstacle jump [^R0407]

Note: the sources give the Burgers vector and velocity symbols with slightly different conventions (for example, one source notes the symbols are not given explicitly in its text) but agree on the form of the relation [^R0094].

# Related concepts

- [dislocation density](/hardening_microstructure/dislocation-density.md)
- [mobile dislocation density](/hardening_microstructure/mobile-dislocation-density.md)
- [strain rate effect on bcc flow stress](/rate_temperature/strain-rate-effect-on-bcc-flow-stress.md)
- [peierls barrier](/rate_temperature/peierls-barrier.md)
- [dislocation theory](/plasticity/dislocation-theory.md)
- [intermittent plasticity](/plasticity/intermittent-plasticity.md)
- [slip system](/plasticity/slip-system.md)
- [resolved shear stress](/plasticity/resolved-shear-stress.md)
- [dynamic strain ageing](/hardening_microstructure/dynamic-strain-ageing.md)
- [portevin-le chatelier effect](/hardening_microstructure/portevin-le-chatelier-effect.md)

[^R0003]: Developing a physics-based model within a crystal plasticity finite element framework to analyze texture evolution and deformation heterogeneity in dual-phase steel materials (2023), p. 42, 81
[^R0011]: Intermittent Plasticity in the Presence of Complex Microstructures (2022), p. 9
[^R0094]: Microstructure-based Description of the Deformation of Metals: Theory and Application (2011), p. 6
[^R0407]: Multiscale Modelling in Sheet Metal Forming (ed. D. Banabic) (2016), p. 370
