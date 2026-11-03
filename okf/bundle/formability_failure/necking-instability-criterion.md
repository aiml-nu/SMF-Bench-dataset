---
type: Phenomenon
title: necking instability criterion
description: Tensile necking begins at maximum load, where the true-stress slope equals the true stress; the resulting uniform true strain depends on the hardening law.
tags: []
sources:
- id: R0412
  resource: /references/R0412.md
  title: Mechanics of Sheet Metal Forming (NPTEL course playlist, NOC)
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Tensile necking begins at maximum load, where the true-stress slope equals the true stress; the resulting uniform true strain depends on the hardening law.

# Key facts

- Tensile instability begins at maximum load, which gives the condition d sigma/d epsilon = sigma (or dP = 0) and defines the uniform true strain epsilon_u.[^R0412]
- For the power-law Swift form with epsilon0 = 0.05, n = 0.25, the necking strain is about 0.2, while a linear hardening law with sigma0 = 250 MPa and K = 350 MPa gives about 0.29.[^R0412]
- The uniform strain predicted for necking depends strongly on the assumed material law, so different hardening models give noticeably different instability strains.[^R0412]

# Equations

- $\frac{d\sigma}{d\epsilon}=\sigma$ — necking (maximum load) condition in tension; sigma is true stress, epsilon true strain[^R0412]
- $\epsilon_u=n-\epsilon_0$ — uniform true strain at necking for sigma = K(epsilon0+epsilon)^n; n is hardening exponent, epsilon0 is pre-strain[^R0412]
- $\epsilon_u=\frac{\sigma_0}{K}$ — necking strain for linear hardening sigma = sigma0 + K epsilon, with sigma0 initial flow stress and K the linear hardening slope[^R0412]

# Related concepts

- [strain hardening exponent](/hardening_microstructure/strain-hardening-exponent.md)
- [true stress and true strain](/testing_characterisation/true-stress-and-true-strain.md)
- [forming limit diagram](/formability_failure/forming-limit-diagram.md)

[^R0412]: Mechanics of Sheet Metal Forming (NPTEL course playlist, NOC) (2024), p. 189, 190
