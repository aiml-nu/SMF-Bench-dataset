---
type: Phenomenon
title: transient hardening
description: Transient hardening is a temporary change in the flow stress and hardening response that occurs right after a strain path change, before the material settles into a stable hardening state.
tags:
- transient hardening
- strain path change
- load reversal
- advanced high-strength steel
- bauschinger effect
- hardening
sources:
- id: R0287
  resource: /references/R0287.md
  title: Strain path dependency in metal plasticity
- id: R0297
  resource: /references/R0297.md
  title: Nonlinear Strain Paths (A/SP 061, Project LM064)
- id: R0302
  resource: /references/R0302.md
  title: 'Strain path dependency in sheet metal: Experiments and models'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Transient hardening is a temporary change in the hardening response and flow stress immediately after a strain path change, before a stable hardening state is reached. It is linked to a smooth elastic-to-plastic transition after load reversal, which makes the reversed yield stress hard to define [^R0287][^R0302]. Its path dependence must be characterised for reliable forming validation of rapidly hardening advanced high-strength steels [^R0297].

# Key facts

### Occurrence and magnitude
- For DC06 transient hardening appears within about 2.5 % shear strain after reversal, independent of pre-strain [^R0302].
- In H340LAD the transient effect is smeared out over about 7.5 % shear strain [^R0302].
- In DP600 the elastic-to-plastic transition in reverse requires about 12 % shear strain [^R0302].
- After a strain path change the metal shows transient hardening, which the dislocation cell model predicts [^R0287].

### Test basis
- The characterisation of path dependence used a test matrix of 882 tests [^R0297].
- The matrix covered 6 steel grades (DDQ, BH210, DP600, DP780, TRIP780, DP980) [^R0297].
- It used 3 pre-strain orientations (rolling, transverse, diagonal) [^R0297].
- Pre-strain levels ranged from 0 to 20% uniaxial and 5 to 10% equal-biaxial, with subsequent tensile orientations from 0 to 90 degrees [^R0297].

# Equations
No equations were given in the source notes.

# Practical guidance
- Path dependence of rapid hardening in advanced high-strength steels should be characterised for reliable forming validation [^R0297].

# Related concepts

- [prestrain](/hardening_microstructure/prestrain.md)
- [strain path change](/hardening_microstructure/strain-path-change.md)
- [dislocation cell structure](/hardening_microstructure/dislocation-cell-structure.md)
- [nonlinear strain path](/plasticity/nonlinear-strain-path.md)
- [bake hardening](/hardening_microstructure/bake-hardening.md)
- [digital image correlation](/testing_characterisation/digital-image-correlation.md)
- [bauschinger effect](/hardening_microstructure/bauschinger-effect.md)
- [work hardening stagnation](/hardening_microstructure/work-hardening-stagnation.md)

[^R0287]: Strain path dependency in metal plasticity (2002), p. 2, 3
[^R0297]: Nonlinear Strain Paths (A/SP 061, Project LM064) (2012), p. 3, 7
[^R0302]: Strain path dependency in sheet metal: Experiments and models (2009), p. 59, 60, 61
