---
type: Model
title: recurrent neural network
description: Neural network with hidden states that carry history, used to learn history-dependent plastic constitutive laws from simulation data.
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

Neural network with hidden states that carry history, used to learn history-dependent plastic constitutive laws from simulation data.

# Key facts

- RNNs use history-dependent hidden states to compute outputs, so they carry information from earlier inputs into later predictions.[^R0299]
- Plasticity can be expressed as an RNN map from the history of spatially averaged strains and microstructure descriptors to the current averaged stress.[^R0299]
- Early RNNs suffer from vanishing or exploding gradients, which hinder backpropagation training on long sequences; LSTM and GRU were developed to mitigate this.[^R0299]
- A GRU is less prone to overfitting and trains faster than an LSTM in this work because it has fewer trainable parameters.[^R0299]

# Equations

- $\bar{\sigma}_t = f(\bar{e}_{1:t}, m, p, t)$ — Averaged stress at increment t as a function of the strain history from the first to current increment, microstructure descriptors m, phase properties p and step label t[^R0299]

# Related concepts

- [gated recurrent unit](/process_design_simulation/gated-recurrent-unit.md)
- [plasticity theory](/plasticity/plasticity-theory.md)
- [representative volume element](/process_design_simulation/representative-volume-element.md)

[^R0299]: Deep learning predicts path-dependent plasticity (2019), p. 2
