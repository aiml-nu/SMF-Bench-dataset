---
type: Property
title: rate sensitivity exponent
description: The rate sensitivity exponent n describes how strongly flow stress or slip rate depends on strain rate or resolved stress in power-law models.
tags:
- rate sensitivity
- power law
- flow stress
- strain rate
- slip rate
- crystal plasticity
sources:
- id: R0062
  resource: /references/R0062.md
  title: A numerical study of the influence of crystal plasticity modeling parameters on the plastic anisotropy of rolled aluminum sheet
- id: R0400
  resource: /references/R0400.md
  title: 'Time-Dependent Springback of Various Sheet Metals: An Experimental Study'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
The rate sensitivity exponent n is the exponent in the power-law slip rate relation that controls how strongly slip rate depends on resolved stress. It describes how flow stress changes with strain rate and its values are small for the four sheets studied. [^R0062][^R0400]

# Key facts
- Increasing the rate exponent n (base 20) increased the average predicted r-value, with a maximum change of 0.025 for AA6016. [^R0062]
- Sensitivity to the rate exponent was larger than sensitivity to the initial or saturation slip strength. [^R0062]
- Rate sensitivity exponents at strain 0.1 were about 0.023 for CP-Ti, 0.0038 for the Mg alloy, 0.019 for IF steel and -0.0093 for the Al alloy. [^R0400]
- The ranking of stress decrease during relaxation differs from the ranking of strain rate sensitivity. [^R0400]

# Equations
- Power-law slip rate relation: the exponent $n$ sets how slip rate scales with resolved stress; $n$ is the rate exponent (base 20 in the cited study). [^R0062]
- Rate sensitivity exponent values: $n$ at strain 0.1 is approximately $0.023$ (CP-Ti), $0.0038$ (Mg alloy), $0.019$ (IF steel), $-0.0093$ (Al alloy). [^R0400]

# Practical guidance
- Because predicted r-values change only modestly with n (maximum 0.025), n should be treated as a sensitive parameter relative to initial or saturation slip strength when calibrating models. [^R0062]

# Related concepts

- [crystal plasticity](/plasticity/crystal-plasticity.md)
- [slip system strength](/hardening_microstructure/slip-system-strength.md)
- [stress relaxation](/springback_residual/stress-relaxation.md)

[^R0062]: A numerical study of the influence of crystal plasticity modeling parameters on the plastic anisotropy of rolled aluminum sheet (2020), p. 12, 17, 18
[^R0400]: Time-Dependent Springback of Various Sheet Metals: An Experimental Study (2020), p. 2, 3
