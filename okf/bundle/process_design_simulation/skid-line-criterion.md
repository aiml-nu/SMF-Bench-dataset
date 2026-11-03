---
type: Model
title: skid line criterion
description: FE-based evaluation criteria combining unbending strain with thinning or major strain to predict skid line offset and quality relevance, with a limit value of 0.2.
tags: []
sources:
- id: R0518
  resource: /references/R0518.md
  title: Prediction and assessment of skid line formation during deep drawing of sheet metal components by using FEM simulation
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

FE-based evaluation criteria combining unbending strain with thinning or major strain to predict skid line offset and quality relevance, with a limit value of 0.2.

# Key facts

- The criteria ubs^2/thin and ubs^2/ms predict both offset and characteristics of skid lines; a limit value of 0.2 was used for both.[^R0518]
- Regression quality between criterion and skid line offset was 87% for ubs^2/thin and 85% for ubs^2/ms.[^R0518]
- In a painted-part perception test with 20 observers, the majority detected all skid lines visible before painting, so the limit value did not need adjustment.[^R0518]
- Accurate skid line prediction requires a fine mesh (master element size 5.0 mm) in the area of the tool radius.[^R0518]

# Equations

- $C_1=\frac{\varepsilon_{ubs}^{2}}{\varepsilon_{thin}}, \quad C_2=\frac{\varepsilon_{ubs}^{2}}{\varepsilon_{ms}}, \quad \text{skid line predicted when } C_i \geq 0.2$ — Skid line criteria: squared unbending strain divided by thinning (C1) or by major strain (C2); a value of 0.2 or more signals a skid line.[^R0518]

# Related concepts

- [unbending strain](/springback_residual/unbending-strain.md)
- [thinning](/formability_failure/sheet-thinning.md)
- [major strain](/plasticity/major-strain.md)
- [skid line](/quality_defects/skid-line.md)
- [finite element simulation](/process_design_simulation/finite-element-simulation.md)

[^R0518]: Prediction and assessment of skid line formation during deep drawing of sheet metal components by using FEM simulation (2021), p. 6
