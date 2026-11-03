---
type: Phenomenon
title: strain signature
description: A strain signature is the characteristic pattern of principal strains at salient locations of a formed part across successive forming stages, revealing where strain concentrates or stops.
tags:
- strain
- forming
- localisation
- circle grid
- process limit
- sheet metal
sources:
- id: R0132
  resource: /references/R0132.md
  title: 'Mechanics of Sheet Metal Forming, Week 3 Lecture 6: Sheet Deformation in Plane Stress'
- id: R0412
  resource: /references/R0412.md
  title: Mechanics of Sheet Metal Forming (NPTEL course playlist, NOC)
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
A strain signature is a plot of principal strains measured at several salient locations of a formed part at successive stages of the process. It shows the pattern of strain loci across locations and stages, indicating where strain localises or where straining stops. Strain signatures differ between processes and stages.

# Key facts

### Measurement
- Strain is measured by printing circle grids on the blank and measuring the deformed ellipses at locations such as cup center, punch corner, cup wall, die corner, flange, and flange edge. [^R0412]

### Interpretation
- Comparing stages shows which regions deform more. [^R0412]
- Strain localisation indicates likely necking, instability or fracture. [^R0412]
- Strain signatures can be obtained for different processes at different stages and help identify deformation localisation. [^R0132]
- Some points on the strain locus may stop straining at later stages when strain gradients are low, marking a process limit. [^R0132]

# Practical guidance
- Use strain signatures across stages to identify deformation localisation and likely failure modes such as necking, instability or fracture. [^R0132][^R0412]

# Related concepts

- [strain locus](/formability_failure/strain-locus.md)
- [strain path](/formability_failure/strain-path.md)
- [circle grid analysis](/testing_characterisation/circle-grid-analysis.md)
- [necking](/formability_failure/necking.md)

[^R0132]: Mechanics of Sheet Metal Forming, Week 3 Lecture 6: Sheet Deformation in Plane Stress (), p. 4, 5
[^R0412]: Mechanics of Sheet Metal Forming (NPTEL course playlist, NOC) (2024), p. 85, 86
