---
type: Model
title: norton-hoff law
description: The Norton-Hoff law is a viscoplastic power-law model relating flow stress to strain rate through a consistency and a rate sensitivity index, with no true yield function.
tags:
- viscoplasticity
- norton-hoff
- strain rate
- consistency
- rate sensitivity
- constitutive law
sources:
- id: R0552
  resource: /references/R0552.md
  title: 'Chapter 5: classification of finiteelement formulations - in Metal Forming Analysis (R.H. Wagoner, J.-L. Chenot)'
- id: R0555
  resource: /references/R0555.md
  title: 'Chapter 1: mathematical background - in Metal Forming Analysis (R.H. Wagoner, J.-L. Chenot)'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
The Norton-Hoff law is a viscoplastic constitutive law in which flow stress is a power function of strain rate, governed by a consistency and a rate sensitivity index. In its simple form it has no strain hardening term. The law is expressed through a power-law potential in the effective strain rate. It has no true yield function.

# Key facts

### Constitutive form
- Flow stress is written as sigma = sigma0 times strain rate raised to an exponent, with the rate sensitivity index m used in the inverse form for strain rate [^R0552]
- The viscoplastic strain rate is the derivative of a potential with respect to stress and depends on the equivalent stress, consistency K and index m [^R0552]
- The Norton-Hoff potential is a power law in the effective strain rate with consistency K and rate exponent m [^R0555]

### Behaviour
- Because the law has no true yield function, it can allow nonreversible straining at very small stress [^R0555]

### Uniaxial tension
- For a uniaxial tension test with constant force under Norton-Hoff behaviour, the strain rate of an incompressible sample follows the power law given below [^R0552]

# Equations
- Strain rate of an incompressible Norton-Hoff sample under constant force: $\dot{\varepsilon}=\left(\frac{F l}{\sigma_0 l_0 S_0}\right)^{1/m}$, where $\dot{\varepsilon}$ is strain rate, $F$ is applied force, $l$ is current length, $l_0$ is initial length, $S_0$ is initial area, $\sigma_0$ is consistency-type stress scale, and $m$ is rate sensitivity [^R0552]
- Viscoplastic deviatoric stress: $s=2K(\sqrt{3}\dot{\bar\varepsilon})^{m-1}\dot\varepsilon$, where $s$ is deviatoric stress, $K$ is consistency, $\dot{\bar\varepsilon}$ is effective strain rate, and $m$ is rate exponent [^R0555]

# Practical guidance
- The notes give no explicit recommendations for applying the law.

# Related concepts

- [material integration scheme](/process_design_simulation/material-integration-scheme.md)
- [strain rate sensitivity](/rate_temperature/strain-rate-sensitivity.md)
- [regularization of rigid plasticity](/process_design_simulation/regularization-of-rigid-plasticity.md)
- [elastoviscoplasticity](/rate_temperature/elastoviscoplasticity.md)

[^R0552]: Chapter 5: classification of finiteelement formulations - in Metal Forming Analysis (R.H. Wagoner, J.-L. Chenot) (2001), p. 25, 26
[^R0555]: Chapter 1: mathematical background - in Metal Forming Analysis (R.H. Wagoner, J.-L. Chenot) (2001), p. 13, 14
