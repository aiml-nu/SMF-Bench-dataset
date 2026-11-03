---
type: Model
title: strain distribution method
description: Analytical approach that splits the total strain among forming stages so that the strain limits for necking are used evenly and each stage remains formable.
tags: []
sources:
- id: R0495
  resource: /references/R0495.md
  title: Process design for multi-stage stretch forming of aluminium alloy aircraft skin
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Analytical approach that splits the total strain among forming stages so that the strain limits for necking are used evenly and each stage remains formable.

# Key facts

- The strain distribution method determines the minimum stage number and the deformation amount of each stage, and evaluates formability with a safety criterion.[^R0495]
- The deformation history of multi-stage forming can be simplified as a simple loading path, so the total final strain equals the sum of the stage strains.[^R0495]
- An equiprobability condition assumes the risk of necking is equal at every stage, which makes the strain distribution as uniform as possible.[^R0495]
- Accuracy of the analytical strain-limit method alone is limited, so it is used mainly for initial estimates of stage number and per-stage strain.[^R0495]

# Equations

- $\varepsilon_{H}^{f_1}\ \text{and}\ \varepsilon_{H}^{f_n}:\ \sum_{i=1}^{n}\varepsilon_i \,\left(1+\sum_{j=1}^{i-1}\alpha_j\right)\text{-type cumulative relation}$ — Eq.(1) of the source: a limit strain for necking in stage n is related to the strains of previous stages and the intermediate heat treatment influence coefficients alpha_j (j-th heat treatment); epsilon_i is the strain of stage i.[^R0495]
- $\sum_{i=1}^{n}\varepsilon_i=\varepsilon_e$ — Eq.(2): the sum of stage strains epsilon_i equals the final strain epsilon_e of the formed part, neglecting deformation defects.[^R0495]

# Related concepts

- [multi-stage stretch forming](/process_design_simulation/multi-stage-stretch-forming.md)
- [intermediate heat treatment](/hardening_microstructure/intermediate-heat-treatment.md)
- [limit strain for necking](/formability_failure/limit-strain-for-necking.md)
- [forming limit diagram](/formability_failure/forming-limit-diagram.md)

[^R0495]: Process design for multi-stage stretch forming of aluminium alloy aircraft skin (2010), p. 1, 2
