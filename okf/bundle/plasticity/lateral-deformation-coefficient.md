---
type: Property
title: lateral deformation coefficient
description: Ratio of transverse to longitudinal logarithmic strain in a tensile specimen, used as a measure of material compressibility (damage and loosening).
tags: []
sources:
- id: R0335
  resource: /references/R0335.md
  title: Condition for transition to an unstable state (necking) of a specimen in tension
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Ratio of transverse to longitudinal logarithmic strain in a tensile specimen, used as a measure of material compressibility (damage and loosening).

# Key facts

- On transition to plastic flow the lateral deformation coefficient tends to 0.5, corresponding to an incompressible material.[^R0335]
- A decrease of the coefficient with further loading indicates loosening (irreversible volume increase) or density decrease typical of the pre-failure stage, i.e. destruction prevails over plastic flow.[^R0335]
- In the elastic region the coefficient is constant and equal to the Poisson ratio.[^R0335]

# Equations

- $\nu = -\frac{\varepsilon_y}{\varepsilon_x} = -\frac{\varepsilon_z}{\varepsilon_x}$ — Lateral deformation coefficient: negative ratio of transverse to longitudinal logarithmic strain; epsilon_x longitudinal, epsilon_y and epsilon_z transverse.[^R0335]
- $\frac{F_0}{F} = \left(\frac{l}{l_0}\right)^{2\nu}$ — Cross-section area ratio as function of length ratio for a compressible plastic medium; F0, F initial and current areas, l0, l lengths.[^R0335]

# Related concepts

- [compressibility](/plasticity/compressibility.md)
- [necking](/formability_failure/necking.md)
- [instability condition for tension](/formability_failure/instability-condition-for-tension.md)
- [void damage](/formability_failure/void-damage.md)

[^R0335]: Condition for transition to an unstable state (necking) of a specimen in tension (2018), p. 3, 4
