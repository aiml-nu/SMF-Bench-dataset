---
type: Model
title: multivariate adaptive regression splines
description: Multivariate adaptive regression splines (MARS) is a statistical response-surface regression method used to predict geometric deviations and compensate toolpaths in single point incremental forming (SPIF).
tags:
- mars
- regression
- spif
- toolpath compensation
- response surface
- springback
sources:
- id: R0447
  resource: /references/R0447.md
  title: 'Single point incremental forming: state-of-the-art and prospects'
- id: R0497
  resource: /references/R0497.md
  title: 'Single point incremental forming: An assessment of the progress and technology trends from 2005 to 2015'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Multivariate adaptive regression splines (MARS) is a statistical regression method used as a response surface to predict formed shape in single point incremental forming (SPIF). It anticipates deviations between the toolpath surfaces and the resulting part geometry so that toolpaths can be compensated. Once calibrated, it can predict a wide range of part configurations.

# Key facts

### Prediction and compensation
- MARS models anticipate deviations between the toolpath surfaces and the resulting part geometry [^R0447]
- Once calibrated, MARS can predict a wide range of part configurations [^R0447]

### Application history
- MARS was first applied to planar and ruled features of 1.5 mm AA 3103 [^R0497]
- MARS was later extended to DC01 and AA 5754 [^R0497]
- MARS was extended to freeform features approximated as ellipsoids [^R0497]

# Related concepts

- [tool path compensation](/springback_residual/toolpath-compensation.md)
- [dimensional accuracy in incremental forming](/quality_defects/dimensional-accuracy-in-incremental-forming.md)

[^R0447]: Single point incremental forming: state-of-the-art and prospects (2018), p. 15
[^R0497]: Single point incremental forming: An assessment of the progress and technology trends from 2005 to 2015 (2017), p. 16, 17
