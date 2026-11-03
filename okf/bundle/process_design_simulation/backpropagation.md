---
type: Model
title: backpropagation
description: Gradient-descent supervised learning rule that propagates output error backwards to adjust weights; training starts from random weights.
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

Gradient-descent supervised learning rule that propagates output error backwards to adjust weights; training starts from random weights.

# Key facts

- Backpropagation requires a differentiable activation function because weight updates depend on the error gradient.[^R0397]
- Networks trained by backpropagation should not have too many layers because training time grows exponentially with layers.[^R0397]

# Equations

- $\Delta w_{ji} = -\eta \frac{\partial E}{\partial w_{ji}}$ — Weight change equals negative learning rate eta times gradient of error E with respect to weight w_ji.[^R0397]

# Related concepts

- [artificial neural network](/process_design_simulation/artificial-neural-network.md)

[^R0397]: Springback Analysis in Bending Through Finite Element Method Based Artificial Neural Networks (2013), p. 39, 40
