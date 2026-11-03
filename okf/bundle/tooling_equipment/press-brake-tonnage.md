---
type: Property
title: press brake tonnage
description: Bending force required on a press brake, which scales strongly with thickness and depends on material, V-die opening and bend length.
tags: []
sources:
- id: R0232
  resource: /references/R0232.md
  title: 'Sheet Metal Gauge Chart: Complete Thickness Reference for Steel, Aluminum & Stainless'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Bending force required on a press brake, which scales strongly with thickness and depends on material, V-die opening and bend length.

# Key facts

- Bending force scales with thickness squared, so doubling thickness roughly quadruples the force needed.[^R0232]
- For air bending of mild steel with an 8 times V-die, bending force is about 8 kN/m at 1 mm and about 72 kN/m at 3 mm.[^R0232]
- Tonnage values are approximate for a 1 m bend length and depend on tensile strength, V-die opening and bend length; the reference advises adding a 20 percent safety margin when selecting press brake capacity.[^R0232]

# Equations

- $F \propto t^{2}$ — Bending force F is proportional to the square of material thickness t, for fixed material and tooling.[^R0232]

# Related concepts

- [sheet metal gauge](/testing_characterisation/sheet-metal-gauge.md)
- [v-die opening](/tooling_equipment/v-die-opening.md)
- [stainless steel](/hardening_microstructure/stainless-steel.md)
- [aluminum](/plasticity/aluminum.md)

[^R0232]: Sheet Metal Gauge Chart: Complete Thickness Reference for Steel, Aluminum & Stainless (2026), p. 7, 11
