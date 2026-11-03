---
type: Model
title: levenberg-marquardt algorithm
description: Damped least-squares training method blending steepest descent and Gauss-Newton, used to train the springback ANN.
tags: []
sources:
- id: R0397
  resource: /references/R0397.md
  title: Springback Analysis in Bending Through Finite Element Method Based Artificial Neural Networks
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Damped least-squares training method blending steepest descent and Gauss-Newton, used to train the springback ANN.

# Key facts

- The Levenberg-Marquardt method acts like steepest descent far from the solution and like Gauss-Newton close to it.[^R0397]
- Increasing the damping factor lambda moves the step toward gradient descent when residual reduction is insufficient.[^R0397]

# Equations

- $(J^{T}J+\lambda I)\,\delta = J^{T}E$ — Levenberg-Marquardt update: J Jacobian, lambda damping factor, I identity, delta weight update vector, E output error vector.[^R0397]

# Related concepts

- [artificial neural network](/process_design_simulation/artificial-neural-network.md)

[^R0397]: Springback Analysis in Bending Through Finite Element Method Based Artificial Neural Networks (2013), p. 43, 44
