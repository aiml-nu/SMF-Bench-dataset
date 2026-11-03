---
type: Model
title: strain path correction
description: Mathematical methods that convert a nonlinear (e.g. bilinear) strain path forming limit curve into an equivalent linear-path curve, mostly assuming conservation of equivalent strain at necking.
tags: []
sources:
- id: R0298
  resource: /references/R0298.md
  title: Comparison of nonlinear strain path correction models for the FLD characterization
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Mathematical methods that convert a nonlinear (e.g. bilinear) strain path forming limit curve into an equivalent linear-path curve, mostly assuming conservation of equivalent strain at necking.

# Key facts

- Most available correction methods (Grumbach-Sanz, Muschenborn-Sonne, Aretz, Leppin, Min et al.) are based on the same assumption of conservation of the equivalent strain, and all discussed correction methods are equivalent to each other.[^R0298]
- Leppin assumed that for the same final strain ratio at the end of the path, the forming limit points have the same equivalent strain, so each strain ratio corresponds to one unique limit regardless of path.[^R0298]
- The equivalent strain assumption is not physically well founded and is no longer valid when the pre-strain is significant.[^R0298]
- In the bilinear test example, a 0.8 mm mild steel sheet pre-strained to (-0.088; 0.12) gave a corrected bilinear forming limit curve close to the linear curve, within experimental error.[^R0298]

# Equations

- $\|OA\| = \int_{O}^{A} \dot{\bar{\varepsilon}}\, dt = \int_{O}^{A} \frac{2}{\sqrt{3}}\sqrt{1+\beta+\beta^2}\,\dot{\varepsilon}_1\, dt$ — von Mises equivalent strain accumulated along path OA, with beta the strain ratio and epsilon_1 the major principal strain.[^R0298]
- $\|OA\| + \|AA'\| = \|OF'\|$ — Equivalent strain conservation rule: the equivalent strain of the pre-strain plus the subsequent path equals the equivalent strain of the corrected linear path to the limit point F'.[^R0298]
- $\|OA_n\| = \sum_{i=0}^{n-1}\|O_iO_{i+1}\| = \frac{2}{\sqrt{3}}\sqrt{1+\beta_{end}+\beta_{end}^2}\,\varepsilon_1^{O_n}$ — Equivalent strain of a continuous path summed over small linear increments, with beta_end the final strain ratio and epsilon_1 the major strain of the corrected point.[^R0298]

# Related concepts

- [forming limit curve](/formability_failure/forming-limit-curve.md)
- [strain path](/formability_failure/strain-path.md)
- [equivalent strain](/plasticity/equivalent-strain.md)
- [nakajima test](/testing_characterisation/nakazima-test.md)
- [curvature and normal pressure correction](/formability_failure/curvature-and-normal-pressure-correction.md)

[^R0298]: Comparison of nonlinear strain path correction models for the FLD characterization (2025), p. 3, 4, 6
