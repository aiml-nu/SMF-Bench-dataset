---
type: Practice
title: tool path compensation
description: Adjusting the programmed tool path to offset springback and dimensional errors in incremental forming so the formed part matches target geometry.
tags:
- toolpath compensation
- springback
- incremental forming
- error compensation
- dimensional accuracy
- closed-loop control
aliases:
- toolpath compensation
sources:
- id: R0405
  resource: /references/R0405.md
  title: Handbook of Flexible and Smart Sheet Forming Techniques (ed. Ajay et al.)
- id: R0447
  resource: /references/R0447.md
  title: 'Single point incremental forming: state-of-the-art and prospects'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Toolpath compensation modifies the programmed tool path so that elastic springback and unwanted plastic deformation are offset, and the formed part matches the target geometry. It predicts or measures deviations between the toolpath surface and the formed geometry and corrects the path accordingly. Methods range from regression-based prediction to closed-loop feedback control.

# Key facts

### Prediction and calibration
- A compensation scheme using multivariate adaptive regression splines (MARS) predicts deviations between toolpath surfaces and formed geometry; it is calibrated for a given material and sheet thickness with a generic test part. [^R0447]

### Feedback and feature-based methods
- Closed-loop control with stereovision feedback achieved axisymmetric parts within ±0.2 mm of target, but needs prior experimentation and was tested only for a limited range of geometries. [^R0447]
- Feature-based error compensation applied to a face-shaped part in Al 1050 (1.5 mm) reduced deviations in identified regions. [^R0447]

### Performance
- Tool path compensation gave about 70% reduction in geometric deviation compared with multipoint forming. [^R0405]
- Designing a slightly larger geometry compensates for shrinkage after hot incremental forming. [^R0405]

# Practical guidance
- Calibrate the MARS-based scheme for the specific material and sheet thickness using a generic test part. [^R0447]
- Prior experimentation is required for closed-loop stereovision control, and its validated geometry range is limited. [^R0447]
- For hot incremental forming, design a slightly larger geometry to offset post-forming shrinkage. [^R0405]

# Related concepts

- [springback](/springback_residual/springback.md)
- [dimensional accuracy](/quality_defects/dimensional-accuracy.md)
- [single point incremental forming](/process_design_simulation/single-point-incremental-forming.md)
- [multivariate adaptive regression splines](/process_design_simulation/multivariate-adaptive-regression-splines.md)

[^R0405]: Handbook of Flexible and Smart Sheet Forming Techniques (ed. Ajay et al.) (2023), p. 64
[^R0447]: Single point incremental forming: state-of-the-art and prospects (2018), p. 15
