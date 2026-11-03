---
type: Model
title: fatigue life estimation from stress cycles
description: Estimates number of load cycles to failure from the amplitude and mean stress of principal stresses using Goodman and S-N curve relations.
tags: []
sources:
- id: R0402
  resource: /references/R0402.md
  title: AI Applications in Sheet Metal Forming (eds. S. Kumar, H.M.A. Hussein)
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Estimates number of load cycles to failure from the amplitude and mean stress of principal stresses using Goodman and S-N curve relations.

# Key facts

- Stress amplitude is half the difference between maximum and minimum principal stresses, and mean stress is half their sum.[^R0402]
- Endurance limit for AISI 310 is taken as half its ultimate tensile strength.[^R0402]
- Fatigue strength is obtained from the Goodman relation between amplitude stress and mean stress, and the cycle count uses an S-N curve approximation with exponent 10^6 in the final form.[^R0402]

# Equations

- $N = \left(\frac{S_n}{S_e}\right)^{\frac{1}{b}} 10^{x}$ — N is number of cycles to failure, S_n fatigue strength from Goodman, S_e endurance limit, b fatigue exponent, x exponent from S-N curve approximation[^R0402]
- $S_e = 0.5\,S_u$ — Endurance limit equals half the ultimate tensile strength S_u[^R0402]
- $b = -\frac{1}{3}\log\left(\frac{\sigma_a}{S_e}\right)$ — Fatigue exponent b from amplitude stress sigma_a and endurance limit[^R0402]
- $\sigma_a = \frac{\sigma_{max}-\sigma_{min}}{2},\quad \sigma_m = \frac{\sigma_{max}+\sigma_{min}}{2}$ — Amplitude stress and mean stress from maximum and minimum principal stresses[^R0402]
- $\frac{\sigma_a}{S_n}+\frac{\sigma_m}{S_u}=1$ — Goodman relation linking amplitude stress, fatigue strength S_n, mean stress and ultimate strength S_u[^R0402]

# Related concepts

- [die life](/tooling_equipment/die-life.md)
- [finite element analysis](/process_design_simulation/finite-element-analysis.md)

[^R0402]: AI Applications in Sheet Metal Forming (eds. S. Kumar, H.M.A. Hussein) (2017), p. 223, 233
