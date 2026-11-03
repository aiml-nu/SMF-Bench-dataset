---
type: Model
title: Tanimura-Voce flow curve model
description: Flow stress model combining strain, strain rate and temperature terms, fitted to isothermal tensile tests for S500MC.
tags: []
sources:
- id: R0550
  resource: /references/R0550.md
  title: Tube and Sheet Metal Forming Processes and Applications (ed. G. Centeno)
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Flow stress model combining strain, strain rate and temperature terms, fitted to isothermal tensile tests for S500MC.

# Key facts

- Flow curves of S500MC were fitted with a Tanimura-Voce type model over 25 to 600 °C and strain rates from 0.0003 to 0.1 1/s.[^R0550]

# Equations

- $k_f = C_1 + (C_2 - C_1)\exp(-C_3\varepsilon_{pl}) + (C_4 - C_5\varepsilon_{pl})\log\left(\frac{\dot{\varepsilon}_{pl}}{\dot{\varepsilon}_{pl,0}}\right) + \frac{C_7\dot{\varepsilon}_{pl}}{C_8}$ — Flow stress k_f as function of equivalent plastic strain, strain rate and temperature-dependent constants C1 to C8, with reference strain rate.[^R0550]

# Related concepts

- [flow stress](/plasticity/flow-stress.md)
- [strain rate hardening](/rate_temperature/strain-rate-hardening.md)

[^R0550]: Tube and Sheet Metal Forming Processes and Applications (ed. G. Centeno) (2022), p. 118, 128
