---
type: Operation
title: homogenization
description: Procedure that transfers microscale stresses and strains to mesoscale RVE values by volume averaging.
tags: []
sources:
- id: R0017
  resource: /references/R0017.md
  title: Microstructural Modelling of Dual-Phase Steels through Polycrystalline Plasticity at RVE Level
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Procedure that transfers microscale stresses and strains to mesoscale RVE values by volume averaging.

# Key facts

- Mesoscopic stress is computed as the volume average of microscopic Cauchy stresses over all elements and their integration points.[^R0017]
- Post-processing homogenization of C3D10 elements uses 4 integration points per element and the current RVE volume given by the product of current edge lengths.[^R0017]
- Mesoscopic principal strains are logarithmic strains of current over initial RVE edge lengths, combined into an equivalent von Mises strain.[^R0017]

# Equations

- $\Sigma_{ij} = \frac{1}{V}\int_V \sigma_{ij}\,dV$ — Mesoscopic stress as volume average of local Cauchy stress over RVE volume V[^R0017]
- $E_{ii} = \ln\left(\frac{L_i}{L_{i0}}\right)$ — Principal logarithmic strain in direction i; L_i current edge length and L_i0 initial edge length[^R0017]
- $E_{eq} = \frac{2}{3\sqrt{2}}\sqrt{(E_{11}-E_{22})^2+(E_{11}-E_{33})^2+(E_{33}-E_{22})^2}$ — Equivalent von Mises strain from mesoscopic principal strains[^R0017]

# Related concepts

- [representative volume element](/process_design_simulation/representative-volume-element.md)
- [stress triaxiality](/formability_failure/stress-triaxiality.md)

[^R0017]: Microstructural Modelling of Dual-Phase Steels through Polycrystalline Plasticity at RVE Level (2019), p. 55, 56
