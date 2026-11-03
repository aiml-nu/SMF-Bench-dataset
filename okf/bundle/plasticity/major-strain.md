---
type: Property
title: major strain
description: The largest in-plane principal strain on a formed sheet surface, used with minor strain to describe the strain path and to characterise skid lines.
tags:
- major strain
- minor strain
- strain path
- skid line
- optical strain measurement
- sheet metal forming
sources:
- id: R0300
  resource: /references/R0300.md
  title: Path-dependent plasticity and 3D discrete forming
- id: R0518
  resource: /references/R0518.md
  title: Prediction and assessment of skid line formation during deep drawing of sheet metal components by using FEM simulation
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Major strain is the largest in-plane principal strain on the surface of a formed sheet. It is used together with minor strain to describe the strain path. Optical strain measurement can determine it, and it is used to detect and characterise skid lines.

# Key facts
- Major strain measured with GOM-ARAMIS allows simple determination of skid lines [^R0518]
- Greater deformation is expected to give a more distinct skid line, so major strain was used to judge skid line characteristics [^R0518]
- The ratio of major to minor strain evolves differently along one-way and two-way forming paths, which is used to characterise the strain path [^R0300]

# Equations
- $\rho = \varepsilon_{2}/\varepsilon_{1}$ is not given in the notes; the major-to-minor strain ratio is referred to only qualitatively, with $\varepsilon_{1}$ the major strain and $\varepsilon_{2}$ the minor strain.

# Practical guidance
- Use GOM-ARAMIS major strain measurements to determine skid lines simply [^R0518]
- Use the major-to-minor strain ratio to characterise the strain path, distinguishing one-way from two-way forming [^R0300]

# Related concepts

- [minor strain](/plasticity/minor-strain.md)
- [non-proportional strain path](/plasticity/non-proportional-strain-path.md)
- [skid line](/quality_defects/skid-line.md)
- [thinning](/formability_failure/sheet-thinning.md)
- [unbending strain](/springback_residual/unbending-strain.md)

[^R0300]: Path-dependent plasticity and 3D discrete forming (2005), p. 3
[^R0518]: Prediction and assessment of skid line formation during deep drawing of sheet metal components by using FEM simulation (2021), p. 4, 5
