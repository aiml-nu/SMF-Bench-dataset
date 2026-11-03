---
type: Model
title: convolutional neural network
description: A convolutional neural network is an image-based deep learning architecture that extracts spatial features from images to recognise patterns, used alone or as a feature extractor.
tags:
- convolutional neural network
- deep learning
- vgg16
- image recognition
- necking detection
- feature extraction
sources:
- id: R0052
  resource: /references/R0052.md
  title: 'Unsupervised Deep Learning for Advanced Forming Limit Analysis in Sheet Metal: A Tensile Test-Based Approach'
- id: R0274
  resource: /references/R0274.md
  title: Tool path planning of consecutive free-form sheet metal stamping with deep learning
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
A convolutional neural network is a deep learning architecture that uses convolutional kernels and a growing receptive field to recognise patterns in images. In this context it extracts spatial features from binary workpiece images and is applied to detect necking. It can be used alone, as a classic CNN or VGG16, or as a feature extractor within cascaded networks.

# Key facts

### Architecture
- A convolutional layer uses kernels to compare local measurements with their surrounding context, and its growing receptive field enables increasingly complex comparisons [^R0052]
- The Siamese numerical network uses the first three convolutional blocks of VGG16 with a 0.5 dropout layer between two fully connected layers of 512 and 256 neurons [^R0052]

### Performance
- A single VGG16 feature extractor outperformed a classic CNN by about 5 percent in test accuracy for both location and stroke when trained on the two-punch data without forming sequences [^R0274]
- With the three-punch dataset, single CNNs reached only about 70 percent accuracy, showing they cannot learn the recursive tool path function for complex parts [^R0274]

# Related concepts

- [siamese network](/process_design_simulation/siamese-network.md)
- [principal component analysis](/process_design_simulation/principal-component-analysis.md)
- [deep learning](/process_design_simulation/deep-learning.md)
- [binary image representation](/process_design_simulation/binary-image-representation.md)

[^R0052]: Unsupervised Deep Learning for Advanced Forming Limit Analysis in Sheet Metal: A Tensile Test-Based Approach (2023), p. 5, 6
[^R0274]: Tool path planning of consecutive free-form sheet metal stamping with deep learning (), p. 28, 33
