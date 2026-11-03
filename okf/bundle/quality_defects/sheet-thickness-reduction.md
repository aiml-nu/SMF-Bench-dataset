---
type: Defect
title: sheet thickness reduction
description: Local thinning of sheet metal during forming, used as a deformation/quality indicator and as a geometric necking criterion.
tags:
- sheet metal forming
- thickness reduction
- necking
- thinning
- deformation indicator
- formability
aliases:
- blank thickness reduction
sources:
- id: R0300
  resource: /references/R0300.md
  title: Path-dependent plasticity and 3D discrete forming
- id: R0342
  resource: /references/R0342.md
  title: 'Damage in sheet metal forming: prediction of necking phenomenon'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Sheet thickness reduction is the local thinning of the sheet during forming. It is used as an indicator of deformation and quality. It has also been used as a geometric necking criterion, which one paper found insufficient compared with the perturbation criterion [^R0342].

# Key facts
- Thickness reductions obtained numerically and experimentally showed good agreement for the discrete die samples [^R0300].
- A necking criterion based only on critical thinning zones (geometric aspects) was found not to be efficient for an industrial automotive part [^R0342].

# Related concepts

- [photogrammetry strain measurement](/testing_characterisation/photogrammetry-strain-measurement.md)
- [finite element simulation](/process_design_simulation/finite-element-simulation.md)
- [necking](/formability_failure/necking.md)

[^R0300]: Path-dependent plasticity and 3D discrete forming (2005), p. 3
[^R0342]: Damage in sheet metal forming: prediction of necking phenomenon (2001), p. 11
