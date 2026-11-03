---
type: Phenomenon
title: inverse creep transient
description: Stress transient after a strain-rate change in solute-drag creep that is opposite to the transient of pure metals and class II alloys; it positively identifies solute-drag creep.
tags: []
sources:
- id: R0424
  resource: /references/R0424.md
  title: Deformation mechanisms in superplastic AA5083 materials
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Stress transient after a strain-rate change in solute-drag creep that is opposite to the transient of pure metals and class II alloys; it positively identifies solute-drag creep.

# Key facts

- After a strain-rate increase under solute-drag creep, flow stress jumps abruptly up and then decays toward the new steady-state value; after a decrease it drops abruptly and then slowly rises.[^R0424]
- Transient decay in AA5083 is controlled by strain, not time: transients decay at about the same rate with strain regardless of how long each step takes.[^R0424]
- The transient stress decays approximately exponentially with strain, with a decay constant of about 0.01 to 0.04.[^R0424]

# Equations

- $\Delta\sigma_t(\varepsilon)=\Delta\sigma_0\exp(-\varepsilon/\gamma)$ — Transient stress remaining at plastic strain epsilon after a rate change; Delta sigma_0 is the initial transient size and gamma the decay strain constant.[^R0424]
- $\sigma_2(\varepsilon)=\sigma_{ss,0}\exp(-\varepsilon/n)+\Delta\sigma_0\exp(-\varepsilon/\gamma)$ — Flow stress after a rate change; sigma_ss,0 is the new steady-state stress, n the stress exponent and gamma the decay strain constant.[^R0424]

# Related concepts

- [solute-drag creep](/rate_temperature/solute-drag-creep.md)
- [strain rate sensitivity](/rate_temperature/strain-rate-sensitivity.md)
- [stress exponent](/rate_temperature/stress-exponent.md)

[^R0424]: Deformation mechanisms in superplastic AA5083 materials (2005), p. 9, 10, 11
