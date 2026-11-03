---
type: Equation
title: bend angle prediction correlation
description: Multiple regression model predicting VDA fracture bend angle from UTS, uniform strain, DIC fracture strain and bend severity.
tags: []
sources:
- id: R0508
  resource: /references/R0508.md
  title: Characterization and Prediction of Plane Strain Bendability in Advanced High-Strength Steels
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Multiple regression model predicting VDA fracture bend angle from UTS, uniform strain, DIC fracture strain and bend severity.

# Key facts

- Tensile-only correlation with UTS and uniform strain gave an R-sq of 0.85, but DIC fracture strain and bend severity were not statistically significant predictors.[^R0508]
- Replacing tensile fracture strain with plane strain VDA fracture strain gave an R-sq of 0.98 with all variables significant at 99% confidence.[^R0508]

# Equations

- $\alpha_{fracture}(^\circ)=C_1\cdot UTS+C_2\cdot\varepsilon_u+C_3\cdot\varepsilon_{DIC,fracture}+C_4\cdot(t/R_p)+C_5$ — Predicted fracture bend angle; UTS in MPa, eps_u tensile strain, eps_DIC,fracture DIC surface fracture strain, t/Rp bend severity, C1 to C5 fitted coefficients.[^R0508]
- $\varepsilon_{f,VDA}=0.0058\left[\alpha_{fracture}+1.4793\,(t/R_p)\right]-1.8703\,\varepsilon_u$ — Predicted plane strain fracture strain from bend angle, bend severity and uniform strain (R-sq 0.92); intended for forming and crash simulation inputs.[^R0508]

# Related concepts

- [bend angle](/springback_residual/bend-angle.md)
- [plane strain fracture strain](/formability_failure/plane-strain-fracture-strain.md)
- [uniform elongation](/formability_failure/uniform-elongation.md)
- [bend severity](/formability_failure/bend-severity.md)

[^R0508]: Characterization and Prediction of Plane Strain Bendability in Advanced High-Strength Steels (2023), p. 14, 15, 16, 17, 18
