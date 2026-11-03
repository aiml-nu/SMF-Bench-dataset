---
type: Phenomenon
title: solute strengthening
description: Strengthening from interstitial solute atoms that act as thermally overcomable pinning points for dislocations; in Ni it lowers the temperature dependence of strength.
tags: []
sources:
- id: R0366
  resource: /references/R0366.md
  title: At extreme strain rates, pure metals thermally harden while alloys thermally soften
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Strengthening from interstitial solute atoms that act as thermally overcomable pinning points for dislocations; in Ni it lowers the temperature dependence of strength.

# Key facts

- Interstitial elements such as C strengthen Ni much more than substitutional elements, which add only a few MPa, because they distort the lattice anisotropically.[^R0366]
- Solute strengthening is thermally controlled, so adding it reduces the anti-thermal slope of strength and can flip the temperature trend.[^R0366]
- For Ni with interstitial carbon, the critical solute content where temperature independence occurs is about 0.4 at%.[^R0366]

# Equations

- $\sigma_s = \left( \left[1 - \left( \frac{kT}{g_0 b^3 \mu_T} \ln\frac{\dot\varepsilon_0}{\dot\varepsilon} \right)\right]^{3/2} \sigma_{c} \right)^{n}$ — Solute stress from Follansbee model; k Boltzmann constant, T temperature, g_0 normalized free energy, b Burgers vector, mu_T temperature-dependent shear modulus, strain rate and reference rate 10^10 per second, sigma_c critical stress (20 GPa), n exponent 1.4.[^R0366]

# Related concepts

- [phonon drag](/rate_temperature/phonon-drag.md)
- [anti-thermal hardening](/rate_temperature/anti-thermal-hardening.md)
- [hotter-is-softer thermal softening](/rate_temperature/hotter-is-softer-thermal-softening.md)

[^R0366]: At extreme strain rates, pure metals thermally harden while alloys thermally soften (2025), p. 4, 5, 6
