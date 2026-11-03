---
type: Model
title: regression model
description: Data-driven models trained on toolpath and process features to predict geometric deviation and select support parameters.
tags: []
sources:
- id: R0265
  resource: /references/R0265.md
  title: Automated parameterization of local support at every toolpath point in robot-based incremental sheet forming
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Data-driven models trained on toolpath and process features to predict geometric deviation and select support parameters.

# Key facts

- Random decision forest achieved the best reported accuracy (RMSE 0.1668, R2 0.99, MAE 0.0941) among the tested models, while linear regression was weakest (R2 0.66).[^R0265]
- The joint data set had 67 predictors and one response over 526734 observations; 9 predictors came from toolpath, 51 from workpiece geometry and 7 from process parameters.[^R0265]
- Support vector machine and Gaussian process regression were trained on a 125000-observation subset due to excessive calculation time.[^R0265]

# Related concepts

- [geometric deviation](/quality_defects/geometric-deviation.md)
- [support force](/process_design_simulation/support-force.md)
- [support angle](/process_design_simulation/support-angle.md)
- [machine learning](/process_design_simulation/machine-learning.md)

[^R0265]: Automated parameterization of local support at every toolpath point in robot-based incremental sheet forming (2019), p. 5, 6
