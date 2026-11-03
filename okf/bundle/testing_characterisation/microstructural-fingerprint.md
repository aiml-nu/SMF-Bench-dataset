---
type: Model
title: microstructural fingerprint
description: Load-dependent elastic defect signature of a microstructure, expressed as its set of elastic instability modes, used to recognise the microstructure and predict its mechanical response.
tags: []
sources:
- id: R0002
  resource: /references/R0002.md
  title: Microstructural Inelastic Fingerprints and Data-Rich Predictions of Plasticity and Damage in Solids
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Load-dependent elastic defect signature of a microstructure, expressed as its set of elastic instability modes, used to recognise the microstructure and predict its mechanical response.

# Key facts

- The fingerprint of a sample is the set of its elastic instability modes; the dominant mode can be used as an image characterising the microstructure for classification.[^R0002]
- Fingerprints of different microstructures can be combined through probability weights to estimate the average response of an unknown microstructure tested to failure, provided library samples were tested under identical boundary conditions.[^R0002]

# Equations

- $\langle\phi_0\rangle=\sum_{i=1}^{N_s} w_i H_i(\epsilon)$ — Predicted average response of an unknown sample as a weighted sum of library responses H_i(epsilon), with weights w_i from projecting its mode onto library modes.[^R0002]

# Related concepts

- [elastic instability mode](/testing_characterisation/elastic-instability-mode.md)
- [deep convolutional neural network](/process_design_simulation/deep-convolutional-neural-network.md)

[^R0002]: Microstructural Inelastic Fingerprints and Data-Rich Predictions of Plasticity and Damage in Solids (2020), p. 4, 9
