---
type: Model
title: machine learning
description: Data-driven learning methods trained on forming data to predict deviations, defects and constitutive behaviour in sheet metal forming.
tags:
- machine learning
- neural networks
- data-driven
- springback
- constitutive modeling
- defect prediction
sources:
- id: R0265
  resource: /references/R0265.md
  title: Automated parameterization of local support at every toolpath point in robot-based incremental sheet forming
- id: R0353
  resource: /references/R0353.md
  title: Simulation of metal forming - Visualization of invisible phenomena in the digital era
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Machine learning refers to learning algorithms trained on experimental forming data to predict geometric deviation, formability and defects, and to optimize local process parameters. In sheet metal forming it is also used to learn constitutive behaviour and to bridge a small number of experiments with phenomenological model parameters. Artificial neural networks and deep learning frameworks are the main methods reported.

# Key facts

### Prediction and process control
- Trained algorithms can predict geometric deviation from path and process parameters, enabling automatic computation of the support force and support angle that minimize deviation at each toolpath point [^R0265]
- Artificial neural networks have been applied in incremental forming to reduce springback, predict formability and predict process performance [^R0265]

### Modeling and defects
- Machine learning and deep learning frameworks have been proposed for constitutive modeling and for predicting defects in sheet metal forming [^R0353]
- Machine learning can serve as an efficient bridge between a small number of experimental measurements and accurate parameters of a phenomenological model [^R0353]

# Practical guidance
- Use trained algorithms to compute support force and support angle automatically at each toolpath point so as to minimize geometric deviation [^R0265]

# Related concepts

- [regression model](/process_design_simulation/regression-model.md)
- [springback](/springback_residual/springback.md)
- [geometric deviation](/quality_defects/geometric-deviation.md)
- [stochastic simulation](/process_design_simulation/stochastic-simulation.md)
- [digital twin](/process_design_simulation/digital-twin.md)

[^R0265]: Automated parameterization of local support at every toolpath point in robot-based incremental sheet forming (2019), p. 1, 2
[^R0353]: Simulation of metal forming - Visualization of invisible phenomena in the digital era (2022), p. 18
