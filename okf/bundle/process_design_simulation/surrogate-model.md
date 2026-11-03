---
type: Model
title: surrogate model
description: A trained neural network that approximates slow finite element results or stamping quality metrics from material and process parameters so that sampling and optimization can run quickly.
tags:
- surrogate model
- neural network
- finite element
- metamodel
- optimization
- sheet metal forming
sources:
- id: R0148
  resource: /references/R0148.md
  title: Lightweight Metal Stamping Optimization Enabled by Artificial Intelligence (ORNL/SPR-2024/3746)
- id: R0509
  resource: /references/R0509.md
  title: Uncertainty quantification for conical hole expansion test of DP800 sheet metal
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
A surrogate model is a trained neural network that predicts stamping quality metrics from material and process parameters. It acts as a fast neural-network approximation of finite element results and replaces the slow solver in sampling studies. This allows fast optimization of the forming process [^R0148][^R0509].

# Key facts

### Architecture and training
- A multi-layer perceptron with three hidden layers of 100 neurons each was used as the surrogate model [^R0148].
- Training used 250 epochs, the ADAM optimizer, MSE loss, a learning rate of 0.001, ReLU hidden activation and sigmoid output activation, with an 80/20 train-test split [^R0148].
- A neural network with 5 hidden layers of 16 nodes each, ReLU activation, MSE loss and the Adam optimiser reached R2 above 0.995 on an unseen test set [^R0509].

### Data splits
- Training and test splits were 77%, 15% and 8% of 1000 samples, with samples drawn by Latin hypercube sampling [^R0509].

### Accuracy
- Mean absolute percent error for draw-in was 11.1% for cases with splitting, 4.7% for cases without splitting and 6.4% for the full test set [^R0148].

# Equations
- Coefficient of determination: $R^2 = 1-\frac{\sum_i(\tilde{\lambda}_i-\bar{\lambda}_i)^2}{\sum_i(\tilde{\lambda}_i-\mu_p(\bar{\lambda}))^2}$ [^R0509], where $\tilde{\lambda}_i$ is the predicted HER, $\bar{\lambda}_i$ is the target HER, and $\mu_p(\bar{\lambda})$ is the mean of the target values.

# Practical guidance
- Use Latin hypercube sampling to generate the training data for the surrogate [^R0509].
- Check accuracy on a held-out test set, for example by reporting R2 and mean absolute percent error, and separately for cases with and without splitting [^R0148][^R0509].

# Related concepts

- [draw-in](/process_design_simulation/draw-in.md)
- [max failure advanced criterion](/formability_failure/max-failure-advanced-criterion.md)
- [neural network training](/process_design_simulation/neural-network-training.md)
- [uncertainty quantification](/process_design_simulation/uncertainty-quantification.md)
- [monte carlo simulation](/process_design_simulation/monte-carlo-simulation.md)

[^R0148]: Lightweight Metal Stamping Optimization Enabled by Artificial Intelligence (ORNL/SPR-2024/3746) (2025), p. 7, 8
[^R0509]: Uncertainty quantification for conical hole expansion test of DP800 sheet metal (2024), p. 9, 10, 11, 14
