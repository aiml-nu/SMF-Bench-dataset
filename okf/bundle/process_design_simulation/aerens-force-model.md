---
type: Model
title: aerens force model
description: Empirical analytical model predicting the axial forming force in SPIF from material strength, thickness, tool diameter, scallop height and wall angle.
tags: []
sources:
- id: R0497
  resource: /references/R0497.md
  title: 'Single point incremental forming: An assessment of the progress and technology trends from 2005 to 2015'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Empirical analytical model predicting the axial forming force in SPIF from material strength, thickness, tool diameter, scallop height and wall angle.

# Key facts

- The axial force is proportional to step down and tool diameter, and the model relates force to ultimate tensile strength.[^R0497]
- The model does not account for strain hardening or sheet anisotropy, and bending is only indirectly considered; it is much faster than finite element models for estimating steady state force.[^R0497]

# Equations

- $F_z \propto R_m^{1.57}\, t^{1.41}\, t_d^{0.9}\, \Delta h^{0.07}\, \cos^{0.0716}\alpha \quad\text{(as reconstructed from the text; exponents uncertain)}$ — Axial force F_z depends on ultimate tensile strength R_m (N/mm2), sheet thickness t (mm), tool diameter t_d (mm), scallop distance Delta h (mm) and wall angle alpha (degrees).[^R0497]

# Related concepts

- [forming force](/process_design_simulation/forming-force.md)
- [tool diameter](/tooling_equipment/tool-diameter.md)
- [strain hardening](/hardening_microstructure/strain-hardening.md)

[^R0497]: Single point incremental forming: An assessment of the progress and technology trends from 2005 to 2015 (2017), p. 6, 8, 9
