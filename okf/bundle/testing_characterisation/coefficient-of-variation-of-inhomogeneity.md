---
type: Property
title: coefficient of variation of inhomogeneity
description: Statistical measure of spread in local deformation values used with kappa/MCF to judge RVE inhomogeneity potential.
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

Statistical measure of spread in local deformation values used with kappa/MCF to judge RVE inhomogeneity potential.

# Key facts

- The inhomogeneity potential kappa/MCF is plotted against the coefficient of variation CV; the combination is proposed as a tool for judging simulation efficiency.[^R0003]
- Mean crossing frequency (MCF) increases from 5.00 per micrometre for the 7x7 model to 55.95 per micrometre for the 101x100 model, while kappa increases from 130.63 to 25048.[^R0003]

# Equations

- $\kappa/\mathrm{MCF}$ — Inhomogeneity potential: ratio of kappa to mean crossing frequency (MCF, per micrometre), used to compare discretization cases[^R0003]
- $CV=\sigma/\mu$ — Coefficient of variation of local deformation values, standard deviation divided by mean[^R0003]

# Related concepts

- [representative volume element](/process_design_simulation/representative-volume-element.md)
- [deformation heterogeneity](/hardening_microstructure/deformation-heterogeneity.md)

[^R0003]: Developing a physics-based model within a crystal plasticity finite element framework to analyze texture evolution and deformation heterogeneity in dual-phase steel materials (2023), p. 139
