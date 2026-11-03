---
type: Model
title: fatigue life assessment methods
description: Total life (S-N, strain-life) and defect tolerant (fracture mechanics) approaches to fatigue design.
tags: []
sources:
- id: R0311
  resource: /references/R0311.md
  title: Residual stress and its role in failure
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Total life (S-N, strain-life) and defect tolerant (fracture mechanics) approaches to fatigue design.

# Key facts

- Endurance limit is the stress below which a component may have infinite life, usually at least 10^7 cycles; not all materials show one.[^R0311]
- At short fatigue lives plastic strain amplitude dominates and ductility matters, whereas for long lives rupture strength is critical.[^R0311]
- Defect tolerant approaches assume an initial flaw and predict growth to a critical size; they are valid for small-scale yielding.[^R0311]
- Leak-before-break design lets a crack penetrate the vessel wall and release pressure before fast fracture.[^R0311]

# Equations

- $\frac{\Delta\sigma}{2} = C_1 (2N_f)^a$ — Basquin law; amplitude of stress range versus reversals to failure, with constants C_1 and a between -1/8 and -1/15[^R0311]
- $\frac{\Delta\varepsilon_{Pl}}{2} = C_2 (2N_f)^b$ — Coffin-Manson law; plastic strain amplitude versus reversals to failure, b about -0.5[^R0311]
- $\frac{\Delta\varepsilon_{Tot}}{2} = C_2 (2N_f)^b + \frac{C_1}{E}(2N_f)^a$ — Total strain amplitude as sum of plastic and elastic parts; E Young's modulus, N_f cycles to failure[^R0311]

# Related concepts

- [shot peening fatigue life enhancement](/formability_failure/shot-peening-fatigue-life-enhancement.md)

[^R0311]: Residual stress and its role in failure (2007), p. 46, 47
