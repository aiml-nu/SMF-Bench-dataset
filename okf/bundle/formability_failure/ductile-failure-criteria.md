---
type: Model
title: ductile failure criteria
description: Phenomenological criteria giving equivalent plastic strain at fracture as a function of stress triaxiality and Lode angle; compared for DP600 steel.
tags: []
sources:
- id: R0055
  resource: /references/R0055.md
  title: Advanced Failure Prediction Methods in Sheet Metal Forming - 5th Forming Technology Forum Zurich 2012 Proceedings
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Phenomenological criteria giving equivalent plastic strain at fracture as a function of stress triaxiality and Lode angle; compared for DP600 steel.

# Key facts

- The Johnson-Cook failure criterion gives fracture strain as a function of stress triaxiality only, excluding temperature and strain rate effects.[^R0055]
- For DP600 steel the Bai-Wierzbicki criterion with six parameters showed the best overall prediction, while the Johnson-Cook criterion gave the poorest fit when all were calibrated to the same data.[^R0055]
- The modified Mohr-Coulomb criterion expresses fracture strain via material hardening constants A and n of the Hollomon law and two calibrated fracture parameters, and is transformed from stress space to strain, triaxiality and Lode angle space using the von Mises model.[^R0055]

# Equations

- $\varepsilon_f = C_1 + C_2 e^{-C_3\eta}$ — Johnson-Cook type fracture strain versus stress triaxiality eta (schematic, reconstructed; C parameters are material constants)[^R0055]

# Related concepts

- [stress triaxiality](/formability_failure/stress-triaxiality.md)
- [lode angle](/plasticity/lode-angle.md)
- [forming limit diagram](/formability_failure/forming-limit-diagram.md)

[^R0055]: Advanced Failure Prediction Methods in Sheet Metal Forming - 5th Forming Technology Forum Zurich 2012 Proceedings (2012), p. 125, 126
