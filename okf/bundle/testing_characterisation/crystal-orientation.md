---
type: Property
title: crystal orientation
description: Crystal orientation is the direction of a grain's or microcrystal's lattice relative to sample or loading axes, described by matrices, Euler angles or Miller indices.
tags:
- crystal orientation
- texture
- EBSD
- slip
- Miller indices
- orientation matrix
sources:
- id: R0003
  resource: /references/R0003.md
  title: Developing a physics-based model within a crystal plasticity finite element framework to analyze texture evolution and deformation heterogeneity in dual-phase steel materials
- id: R0011
  resource: /references/R0011.md
  title: Intermittent Plasticity in the Presence of Complex Microstructures
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Crystal orientation describes how the crystal lattice of a grain or microcrystal is aligned relative to the sample axes or loading axis. It can be expressed with an orientation matrix, Euler angles or Miller indices. Orientation influences which deformation mechanisms, such as slip, are activated and is used to analyse texture.

# Key facts

### Representation
- An orientation matrix is formed from the sample normal and rolling direction Miller indices, normalised, and rotated by an optional error-angle rotation about the y and z axes [^R0003]
- Pole figures for the ferrite phase are plotted with Miller indices such as (001), (011) and (-111) [^R0003]

### Analysis and interaction with other factors
- Orientation analysis of grains is carried out in MTEX from EBSD data [^R0003]
- Crystal orientation alone did not predict the stress at which CTZ microcrystals deformed, because it interacts with other factors such as dislocation density [^R0011]

# Equations
- Orientation matrix: built from normalised sample normal and rolling direction Miller indices, with an optional error-angle rotation about the y and z axes [^R0003]

# Practical guidance
- Use EBSD data with MTEX to determine grain orientations and plot pole figures for each phase [^R0003]

# Related concepts

- [texture](/hardening_microstructure/texture.md)
- [EBSD](/testing_characterisation/ebsd.md)
- [pole figure](/testing_characterisation/pole-figure.md)
- [schmid factor](/plasticity/schmid-factor.md)
- [schmid law](/plasticity/schmid-s-law.md)
- [ferroelastic domain nucleation](/plasticity/ferroelastic-domain-nucleation.md)

[^R0003]: Developing a physics-based model within a crystal plasticity finite element framework to analyze texture evolution and deformation heterogeneity in dual-phase steel materials (2023), p. 206, 207, 224, 225
[^R0011]: Intermittent Plasticity in the Presence of Complex Microstructures (2022), p. 115
