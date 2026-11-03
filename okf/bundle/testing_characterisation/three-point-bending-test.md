---
type: Test Method
title: three-point bending test
description: A bending test with a central punch and two supports, used to measure sheet stiffness or characterise springback and flow behaviour at low cost.
tags:
- bending test
- three-point bending
- springback
- stiffness
- sheet metal
- flow curve
sources:
- id: R0092
  resource: /references/R0092.md
  title: Springback compensation for spring steels
- id: R0404
  resource: /references/R0404.md
  title: Experimental and numerical study of process limits for deep drawing of dome-structured sheet metals (C.G. Dengiz, K. Yildizli)
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
The three-point bending test is a low-cost bending test in which a sample is loaded by a central punch against supports. It is used at-line to characterise a batch's springback behaviour and identify its flow curve, and it is also used to measure stiffness of planar and structured sheet from the elastic slope of force versus displacement. The test is described by DIN EN ISO 7438. [^R0092]

# Key facts

### Test setups
- The standard permits three setups: two support rollers with a punch, a V-die with a punch, or a clamping mechanism. [^R0092]
- The two-roller setup with a punch is considered the most promising because it has less friction than the V-die setup and simpler kinematics than the clamping setup. [^R0092]
- In all three setups the sample is a rectangular strip. [^R0092]

### Cost
- Three-point bending equipment is a modest investment compared with universal testing machines used for tensile tests, and sample preparation costs are lower. [^R0092][^R0092]

### Example test conditions
- Supports and punch edges were chamfered with 3 mm radii; the preload was 5 N, punch speed 15 mm/min, and no lubricant was used. [^R0404]

### Stiffness
- The slope of the elastic part of the punch force-displacement curve indicates stiffness. [^R0404]
- The 3 mm dome sheet had essentially the same stiffness as planar sheet, attributed to insufficient strain hardening. [^R0404]

# Equations
No equations are given in the source notes.

# Practical guidance
- The two-roller setup with a punch is the preferred configuration given lower friction and simpler kinematics. [^R0092]

# Related concepts

- [flow curve](/hardening_microstructure/flow-curve.md)
- [springback](/springback_residual/springback.md)
- [tensile test](/testing_characterisation/tensile-test.md)
- [stiffness](/springback_residual/stiffness.md)
- [moment of inertia](/springback_residual/moment-of-inertia.md)
- [dome structure](/process_design_simulation/dome-structure.md)

[^R0092]: Springback compensation for spring steels (2024), p. 1, 2, 3
[^R0404]: Experimental and numerical study of process limits for deep drawing of dome-structured sheet metals (C.G. Dengiz, K. Yildizli) (2017), p. 4, 8, 13
