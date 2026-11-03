---
type: Property
title: cleavage stress
description: Normal stress needed to cleave a crystal or initiate cleavage; theoretically about E/10 for iron, reduced in practice by stress amplification at particles and slip bands.
tags: []
sources:
- id: R0050
  resource: /references/R0050.md
  title: 'Failure of Metals I: Brittle and Ductile Fracture'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Normal stress needed to cleave a crystal or initiate cleavage; theoretically about E/10 for iron, reduced in practice by stress amplification at particles and slip bands.

# Key facts

- For iron with E = 200 GPa, b = 0.3 nm and surface energy about 1 J/m2, the theoretical cleavage stress is about E/10, much higher than measured values, so stress amplification mechanisms must act.[^R0050]
- In the Cottrell growth-controlled model the cleavage stress scales with grain size as d^-1/2 and is independent of temperature.[^R0050]
- Cleavage stress in zinc sheets increases as plastic strain on the basal plane increases.[^R0050]

# Equations

- $\sigma_c = (E\gamma_S/b)^{1/2}$ — Theoretical cleavage stress; E Young modulus, γS surface energy, b Burgers vector magnitude[^R0050]
- $\sigma_f = k'_y d^{-1/2}$ — Cottrell cleavage stress; d grain size, k'y depends on shear modulus, surface energy and Hall-Petch coefficient[^R0050]
- $\sigma_y = \sigma_i + k_y d^{-1/2}$ — Hall-Petch relation; σi lattice friction stress, ky Hall-Petch coefficient, d grain size[^R0050]

# Related concepts

- [cleavage fracture](/formability_failure/cleavage-fracture.md)
- [hall-petch relation](/hardening_microstructure/hall-petch-relation.md)
- [beremin model](/formability_failure/beremin-model.md)

[^R0050]: Failure of Metals I: Brittle and Ductile Fracture (2016), p. 8, 18
