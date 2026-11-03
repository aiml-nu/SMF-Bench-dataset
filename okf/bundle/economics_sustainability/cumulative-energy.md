---
type: Model
title: cumulative energy
description: Cumulative energy is the total energy invested in the mass of metal passing down a supply chain, computed by scaling each process energy by the cumulative yield.
tags: []
sources:
- id: R0535
  resource: /references/R0535.md
  title: Assessing the potential of yield improvements, through process scrap reduction, for energy and CO2 abatement in the steel and aluminium sectors
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Cumulative energy is the total energy invested in the mass of metal passing down a supply chain, computed by scaling each process energy by the cumulative yield.

# Key facts

- Process energies cannot be summed directly; each upstream process value must be scaled by the yield to account for metal lost downstream.[^R0535]
- Cumulative energy and CO2 graphs plotted against cumulative yield form a rotated-L shape, where the vertical stem is set by liquid metal production energy and the horizontal branch by forming and fabrication yield losses.[^R0535]

# Equations

- $E_{cum,i} = E_i + \frac{E_{cum,i-1}}{Y_i}$ — Cumulative energy after process i; E_i is process energy per tonne of output, Y_i is process yield (the division scales upstream energy to the input required).[^R0535]

# Related concepts

- [yield](/economics_sustainability/yield.md)
- [embodied energy](/economics_sustainability/embodied-energy.md)

[^R0535]: Assessing the potential of yield improvements, through process scrap reduction, for energy and CO2 abatement in the steel and aluminium sectors (2011), p. 3, 6
