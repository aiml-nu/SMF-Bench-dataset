---
type: Model
title: exergy analysis
description: Accounting method that tracks exergy (useful work potential) of material, work and heat streams entering and leaving a manufacturing system to quantify irreversibility and environmental impact.
tags: []
sources:
- id: R0537
  resource: /references/R0537.md
  title: Exergy analysis of incremental sheet forming
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Accounting method that tracks exergy (useful work potential) of material, work and heat streams entering and leaving a manufacturing system to quantify irreversibility and environmental impact.

# Key facts

- An exergy balance for a manufacturing system equates exergy in (material, work, heat) to exergy out (products, work, heat) plus exergy lost, where lost exergy is the work beyond the minimum required for forming.[^R0537]
- Exergy of heat flows is computed as (1 - T0/T) times the heat quantity, with the reference state at T0 = 298.15 K and p0 = 101.3 kPa.[^R0537]
- Exergy analysis can be applied to a forming machine control volume or to a wider supply chain control volume, and results can differ substantially depending on the boundary chosen.[^R0537]

# Equations

- $B_{in} + B_{W,in} + B_{Q,in} = B_{out} + B_{W,out} + B_{Q,out} + B_{loss}$ — Exergy balance of a manufacturing system; B are exergy flows of material, work and heat streams, B_loss is exergy destroyed[^R0537]

# Related concepts

- [degree of perfection](/economics_sustainability/degree-of-perfection.md)
- [embodied energy](/economics_sustainability/embodied-energy.md)
- [incremental sheet forming](/process_design_simulation/incremental-sheet-forming.md)

[^R0537]: Exergy analysis of incremental sheet forming (2012), p. 3, 4, 6
