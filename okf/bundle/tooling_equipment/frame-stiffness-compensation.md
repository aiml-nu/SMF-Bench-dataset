---
type: Operation
title: frame stiffness compensation
description: Correction of prescribed actuator displacement for elastic stretching of the test machine during non-proportional tests.
tags: []
sources:
- id: R0302
  resource: /references/R0302.md
  title: 'Strain path dependency in sheet metal: Experiments and models'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Correction of prescribed actuator displacement for elastic stretching of the test machine during non-proportional tests.

# Key facts

- Without compensation, the tensile strain in an orthogonal test increased by about 6 % during the shear phase because the stored elastic load in the frame relaxed as the tensile stress dropped.[^R0302]
- The compensation uses a linear force-stiffness relation applied through an open loop force feedback, implemented in the motion controller.[^R0302]

# Related concepts

- [twente biaxial tester](/testing_characterisation/twente-biaxial-tester.md)
- [strain path change](/hardening_microstructure/strain-path-change.md)

[^R0302]: Strain path dependency in sheet metal: Experiments and models (2009), p. 51, 52, 53, 54
