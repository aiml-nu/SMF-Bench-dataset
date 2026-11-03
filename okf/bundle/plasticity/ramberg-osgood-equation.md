---
type: Model
title: ramberg-osgood equation
description: Standard non-linear stress-strain relation combining a linear elastic term and a power-law plastic term.
tags: []
sources:
- id: R0376
  resource: /references/R0376.md
  title: 'MMSM 1 - Handout: Plasticity and Hardening'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Standard non-linear stress-strain relation combining a linear elastic term and a power-law plastic term.

# Key facts

- The first term of the Ramberg-Osgood equation represents linear elastic behaviour and the second term the non-linear plastic part.[^R0376]
- For low stresses the non-linear term is small compared with the linear term.[^R0376]
- Commonly used values of the Ramberg-Osgood exponent n are about 5 or greater; n measures the non-linearity of the curve.[^R0376]

# Equations

- $\varepsilon = \frac{\sigma}{E} + 0.002\left(\frac{\sigma}{\sigma_y}\right)^{n}$ — Total strain: epsilon strain, sigma stress, E initial elastic modulus, sigma_y yield strength (0.2% proof stress), n Ramberg-Osgood exponent (strain hardening exponent).[^R0376]

# Related concepts

- [yield strength](/plasticity/yield-strength.md)
- [tangent modulus](/hardening_microstructure/tangent-modulus.md)
- [strain hardening](/hardening_microstructure/strain-hardening.md)

[^R0376]: MMSM 1 - Handout: Plasticity and Hardening (), p. 2
