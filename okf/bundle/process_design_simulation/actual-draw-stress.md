---
type: Property
title: actual draw stress
description: Draw stress with friction and nonhomogeneous deformation, per the Schey equation; increases with friction coefficient and decreases with a larger die angle.
tags: []
sources:
- id: R0403
  resource: /references/R0403.md
  title: 'Metal Forming Processes: Fundamentals (Z. Huda)'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Draw stress with friction and nonhomogeneous deformation, per the Schey equation; increases with friction coefficient and decreases with a larger die angle.

# Key facts

- Friction at the work-die interface causes nonhomogeneous deformation, so actual draw stress depends on the area ratio, die angle, and friction coefficient.[^R0403]
- In the Schey equation the friction term is mu divided by tan(alpha), so a higher friction coefficient or a smaller entrance angle raises the draw stress.[^R0403]

# Equations

- $\sigma_d = Y_f\left(1+\frac{\mu}{\tan\alpha}\right)\phi\varepsilon$ — sigma_d actual draw stress, mu die-work friction coefficient, alpha entrance angle, phi nonhomogeneous deformation factor[^R0403]
- $\phi = 0.88 + 0.12\frac{D}{L_c}$ — phi nonhomogeneous deformation factor, D average diameter, L_c contact length[^R0403]
- $F_d = \sigma_d A_f$ — F_d actual draw force (N)[^R0403]

# Related concepts

- [ideal draw stress](/process_design_simulation/ideal-draw-stress.md)
- [contact length](/process_design_simulation/contact-length.md)
- [coefficient of friction](/tribology/coefficient-of-friction.md)
- [flow stress](/plasticity/flow-stress.md)

[^R0403]: Metal Forming Processes: Fundamentals (Z. Huda) (2024), p. 156, 157
