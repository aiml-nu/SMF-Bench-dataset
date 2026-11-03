---
type: Model
title: dislocation density based hardening
description: Hardening model in which mobile and forest dislocation densities evolve with interaction mechanisms (self, coplanar, glissile, Hirth and Lomer-Cottrell locks) and set the flow stress.
tags: []
sources:
- id: R0003
  resource: /references/R0003.md
  title: Developing a physics-based model within a crystal plasticity finite element framework to analyze texture evolution and deformation heterogeneity in dual-phase steel materials
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Hardening model in which mobile and forest dislocation densities evolve with interaction mechanisms (self, coplanar, glissile, Hirth and Lomer-Cottrell locks) and set the flow stress.

# Key facts

- Mobile dislocation density is calculated with a multiplicative interaction matrix covering self, co-planar, glissile, Hirth lock and Lomer-Cottrell lock interactions.[^R0003]
- The dislocation interaction factors were taken from experimental literature for temperature-dependent dislocation-density crystal plasticity models.[^R0003]

# Related concepts

- [dislocation density](/hardening_microstructure/dislocation-density.md)
- [strain hardening](/hardening_microstructure/strain-hardening.md)
- [crystal plasticity finite element method](/process_design_simulation/crystal-plasticity-finite-element-method.md)

[^R0003]: Developing a physics-based model within a crystal plasticity finite element framework to analyze texture evolution and deformation heterogeneity in dual-phase steel materials (2023), p. 145
