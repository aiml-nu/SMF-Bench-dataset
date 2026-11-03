---
type: Equipment
title: deep convolutional neural network
description: Image-recognition network used to classify EIM fingerprints and estimate probability weights for predicting mechanical response of unknown microstructures.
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

Image-recognition network used to classify EIM fingerprints and estimate probability weights for predicting mechanical response of unknown microstructures.

# Key facts

- In the presented workflow, mode identification is treated as a face-recognition problem and a standard deep CNN implemented in TensorFlow estimates the probability weights.[^R0002]
- Prediction accuracy exceeds 90% when there are more than 10 initial realisations for each of more than 10 library microstructures and testing strain above 0.1%.[^R0002]
- Neural network training for 20 microstructural classes took about 2 days on one CPU.[^R0002]

# Related concepts

- [microstructural fingerprint](/testing_characterisation/microstructural-fingerprint.md)
- [elastic instability mode](/testing_characterisation/elastic-instability-mode.md)

[^R0002]: Microstructural Inelastic Fingerprints and Data-Rich Predictions of Plasticity and Damage in Solids (2020), p. 9, 11
