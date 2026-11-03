---
type: Model
title: kinematic hardening model
description: Constitutive model that represents the Bauschinger effect; reliable for simple strain-path reversals but not for multi-directional cross-loading in curved walls.
tags: []
sources:
- id: R0452
  resource: /references/R0452.md
  title: Springback (AHSS Application Guidelines)
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Constitutive model that represents the Bauschinger effect; reliable for simple strain-path reversals but not for multi-directional cross-loading in curved walls.

# Key facts

- A basic isotropic hardening model assumes equal tension and compression strength, so it cannot predict springback for most stampings.[^R0452]
- The Yoshida-Uemori model captures the Bauschinger effect but is best limited to linear sections with simple strain path reversal; it is inaccurate for cross-loading in curved walls and stretch flanges.[^R0452]
- A homogeneous anisotropic hardening model was developed for cross-loading and gave a better dimensional match than the Yoshida-Uemori model in S-rail tests on 1.4 mm 1500 MPa martensitic steel.[^R0452]

# Related concepts

- [bauschinger effect](/hardening_microstructure/bauschinger-effect.md)
- [springback](/springback_residual/springback.md)
- [tension-compression test](/testing_characterisation/tension-compression-test.md)

[^R0452]: Springback (AHSS Application Guidelines) (2021), p. 9, 10
