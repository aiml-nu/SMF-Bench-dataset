---
type: Model
title: gated recurrent unit
description: Recurrent neural network cell with reset and update gates that control how past hidden states and new inputs are combined; used here with a secondary hidden state for nontemporal inputs.
tags: []
sources:
- id: R0299
  resource: /references/R0299.md
  title: Deep learning predicts path-dependent plasticity
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Recurrent neural network cell with reset and update gates that control how past hidden states and new inputs are combined; used here with a secondary hidden state for nontemporal inputs.

# Key facts

- In the modified GRU, a secondary hidden state carries nontemporal microstructure inputs so that they are protected from corruption by the reset gate.[^R0299]
- The modified architecture adds weights and biases, increasing model complexity and training time, but lets cells capture interactions between temporal and nontemporal inputs.[^R0299]

# Equations

- $r_t = \mathrm{sig}(W_r \cdot [h_{t-1}, x_t, h_f] + b_r)$ — Reset gate; h_{t-1} previous hidden state, x_t input at increment t, h_f secondary hidden state for nontemporal features[^R0299]
- $z_t = \mathrm{sig}(W_z \cdot [h_{t-1}, x_t, h_f] + b_z)$ — Update gate controlling the influence of the candidate state on the output[^R0299]
- $\hat{h}_t = \tanh(W \cdot [r_t \times h_{t-1}, x_t, h_f] + b)$ — Candidate hidden state built from gated previous state and inputs[^R0299]
- $h_t = o_t = (1 - z_t) \times h_{t-1} + z_t \times \hat{h}_t$ — New hidden state and unit output as a mix of previous state and candidate state[^R0299]

# Related concepts

- [recurrent neural network](/process_design_simulation/recurrent-neural-network.md)

[^R0299]: Deep learning predicts path-dependent plasticity (2019), p. 2, 3
