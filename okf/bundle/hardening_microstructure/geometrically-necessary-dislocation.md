---
type: Phenomenon
title: geometrically necessary dislocation
description: Geometrically necessary dislocations are dislocations required for geometric compatibility of non-uniform plastic deformation, whose density is linked to local lattice curvature and misorientation gradients.
tags:
- dislocations
- geometrically necessary dislocations
- strain gradient
- HREBSD
- back stress
- misorientation
sources:
- id: R0003
  resource: /references/R0003.md
  title: Developing a physics-based model within a crystal plasticity finite element framework to analyze texture evolution and deformation heterogeneity in dual-phase steel materials
- id: R0004
  resource: /references/R0004.md
  title: Modeling Near-Crack-Tip Plasticity From Nano- to Micro-Scales
- id: R0098
  resource: /references/R0098.md
  title: Experimental identification of CP-Cu yield surface and its evolution due to complex loading pre-deformation
- id: R0283
  resource: /references/R0283.md
  title: 'Multi-strain path deformation behavior of AA6016-T4: Experiments and crystal plasticity modeling'
- id: R0347
  resource: /references/R0347.md
  title: 'Mechanical and microstructural single-crystal Bauschinger effects: Observation of reversible plasticity in copper during bending'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Geometrically necessary dislocations (GNDs) are dislocations required to maintain internal geometric compatibility during non-uniform plastic deformation. They accommodate lattice curvature and accumulate in strain gradient fields, for example near hard phases or in misoriented grains. Their importance increases as characteristic dimensions decrease.[^R0004][^R0347][^R0003]

# Key facts

### Origin and location
- GNDs are required for compatible deformation of heterogeneous grains and accumulate near hard phases and in misoriented grains.[^R0003]
- Formation of GNDs increases near martensite because the neighbouring hard phase restrains plastic deformation of the ferrite.[^R0003]
- Bending necessarily produces GNDs to accommodate lattice curvature.[^R0347]
- GNDs are accumulated in strain gradient fields due to lattice geometric constraints.[^R0283]

### Scale dependence
- GNDs become increasingly important as characteristic dimensions decrease.[^R0004]
- Apparent increases in flow strength at small length scales are attributed to storage of GNDs near localized gradients such as crack tips or precipitates.[^R0004]

### Measurement
- The kernel average misorientation from EBSD correlates with GND content and plastic strain.[^R0283]
- The kernel average misorientation serves as an approximate measure of local GND content.[^R0347]
- HREBSD measurements are used to determine GND density.[^R0283]

### Quantitative observations
- In unstrained AA6016-T4, measured GND density was 8.2e13 m^-2, slightly above the EPSC initial total dislocation density of 4.68e13 m^-2.[^R0283]
- HREBSD showed an approximately linear increase of GND density with strain for uniaxial, biaxial and plane-strain pre-strain paths.[^R0283]

### Mechanical effects
- GNDs are expected to make the Bauschinger effect more visible than statistically stored dislocations.[^R0347]
- Accumulation of GNDs produces localized back stress; it was cited as a source of back stress in pre-deformed CP-Cu.[^R0098]

# Practical guidance
- Use kernel average misorientation from EBSD as an approximate proxy for local GND content.[^R0347]

# Related concepts

- [statistically stored dislocation](/hardening_microstructure/statistically-stored-dislocation.md)
- [back stress](/hardening_microstructure/back-stress.md)
- [kinematic hardening](/hardening_microstructure/kinematic-hardening.md)
- [mobile dislocation density](/hardening_microstructure/mobile-dislocation-density.md)
- [martensite phase effect on ferrite deformation](/hardening_microstructure/martensite-phase-effect-on-ferrite-deformation.md)
- [strain gradient plasticity](/plasticity/strain-gradient-plasticity.md)
- [conventional crystal plasticity](/plasticity/conventional-crystal-plasticity.md)
- [hrebsd](/testing_characterisation/hrebsd.md)
- [kernel average misorientation](/testing_characterisation/kernel-average-misorientation.md)
- [bauschinger effect](/hardening_microstructure/bauschinger-effect.md)
- [size effect in micro-scale plasticity](/hardening_microstructure/size-effect-in-micro-scale-plasticity.md)

[^R0003]: Developing a physics-based model within a crystal plasticity finite element framework to analyze texture evolution and deformation heterogeneity in dual-phase steel materials (2023), p. 86, 88
[^R0004]: Modeling Near-Crack-Tip Plasticity From Nano- to Micro-Scales (2010), p. 3, 15
[^R0098]: Experimental identification of CP-Cu yield surface and its evolution due to complex loading pre-deformation (2025), p. 11
[^R0283]: Multi-strain path deformation behavior of AA6016-T4: Experiments and crystal plasticity modeling (2022), p. 6, 10
[^R0347]: Mechanical and microstructural single-crystal Bauschinger effects: Observation of reversible plasticity in copper during bending (2010), p. 2, 3, 4
