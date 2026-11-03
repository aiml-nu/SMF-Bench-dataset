---
type: Property
title: stress intensity factor
description: The stress intensity factor quantifies the amplitude of the crack-tip stress field in linear elastic fracture mechanics, and residual stress adds to it through superposition.
tags:
- fracture mechanics
- stress intensity factor
- residual stress
- crack tip
- mode I
- weight function
sources:
- id: R0307
  resource: /references/R0307.md
  title: Measurement of Residual Stresses Using Fracture Mechanics Weight Functions
- id: R0311
  resource: /references/R0311.md
  title: Residual stress and its role in failure
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
The stress intensity factor is a measure of the crack-tip stress field intensity in fracture mechanics. It describes the amplitude of the crack-tip stress field in linear elastic fracture mechanics. In residual stress measurement it is inferred from measured strains rather than measured directly. Residual stress contributes to it additively via superposition.

# Key facts

### Residual stress contribution
- Residual stress contribution to the stress intensity can be calculated by replacing residual stresses on the crack plane with equivalent crack face tractions and using weight functions. [^R0311]
- Residual stress intensity becomes insignificant when a surface crack depth exceeds about twice the length of the local tensile residual stress zone. [^R0311]
- For brittle materials, K_total = K_appl + K_RS if the sum is nonnegative, otherwise K_total is zero. [^R0311]

### Modes
- Mode I stress intensity factor is caused by stress normal to the crack face; mode II is caused by shear. [^R0307]
- When the residual stress field is normal to the crack with no shear, only the mode I stress intensity factor needs to be considered in the strain relation. [^R0307]

# Equations
- Mode I stress intensity for a centre crack of length 2a under far-field stress: $K_I=\sigma_\infty\sqrt{\pi a}$, where $K_I$ is the mode I stress intensity factor, $\sigma_\infty$ the far-field stress and $a$ the half crack length. [^R0311]
- Residual stress intensity factor: $K^{RS}_I(a)=\int_0^a \sigma^{RS}(x)\,w_p(a,x)\,dx$, where $\sigma^{RS}(x)$ is the residual stress along the crack plane, $w_p(a,x)$ the weight function and $x$ the position along the crack plane. [^R0311]

# Practical guidance
- Residual stress intensity can be neglected for surface cracks deeper than about twice the length of the local tensile residual stress zone. [^R0311]
- Only mode I needs consideration in the strain relation when residual stress is normal to the crack with no shear. [^R0307]

# Related concepts

- [residual stress](/springback_residual/residual-stress.md)
- [weight function](/formability_failure/weight-function.md)
- [weight function method](/testing_characterisation/weight-function-method.md)
- [fracture toughness](/formability_failure/fracture-toughness.md)
- [elastic follow-up](/rate_temperature/elastic-follow-up.md)

[^R0307]: Measurement of Residual Stresses Using Fracture Mechanics Weight Functions (2000), p. 1, 3
[^R0311]: Residual stress and its role in failure (2007), p. 33, 34, 35, 36, 37
