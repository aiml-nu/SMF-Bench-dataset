---
type: Model
title: deep learning
description: Deep learning uses multi-layer neural networks as surrogates and analysis tools in sheet metal forming, such as predicting punch parameters from workpiece shape images.
tags:
- deep learning
- neural networks
- surrogate modelling
- punch parameters
- sheet metal forming
- LSTM
sources:
- id: R0274
  resource: /references/R0274.md
  title: Tool path planning of consecutive free-form sheet metal stamping with deep learning
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Deep learning applies multi-layer neural network methods to sheet metal forming tasks such as tool path generation, surrogate modelling and process monitoring. Neural network architectures such as CNN, VGG16, LSTM and GAN are used as surrogates to predict punch parameters from images of workpiece shape. Trained models can be guided by comparing input workpiece shapes to generalise to forming patterns absent from the training data.

# Key facts

### Model behaviour and insight
- Deep learning models can be guided by comparing input workpiece shapes to improve generalisation to forming patterns absent from the training data.[^R0274]
- AI-based feature selection and extraction methods can provide insights about the free-form stamping process from input images.[^R0274]

### Performance
- Single LSTM models trained on the larger dataset of three-punch sequences reached over 90 percent generalisation accuracy, outperforming single feature extractors and cascaded networks, which reached about 70 to 76 percent.[^R0274]

### Training setup
- Deep learning models were trained with Adam at default hyperparameters in Keras with TensorFlow 2.2.0 on an NVIDIA Quadro RTX 6000 GPU.[^R0274]
- Regression on continuous punch parameters is trained with mean squared error and an exponentially decaying learning rate, with a decay rate of 0.96 over 100000 decay steps.[^R0274]

# Equations
- Mean squared error objective: $J(\theta;X,Y)=\frac{1}{m}\sum_{j=1}^{m}(y_j-\hat{y}_j)^2$, where $y_j$ is the ground truth and $\hat{y}_j$ the prediction for punch location or stroke, and $m=2$ tasks.[^R0274]
- Exponentially decaying learning rate: $\eta=\eta_0\cdot r_d^{\,t_d/T_d}$, where $\eta$ is the current rate, $\eta_0$ the initial rate, $r_d$ the decay rate (0.96), $t_d$ the current decay step and $T_d$ the total decay steps (100000).[^R0274]

# Related concepts

- [long short-term memory network](/process_design_simulation/long-short-term-memory-network.md)
- [tool path planning](/process_design_simulation/tool-path-planning.md)
- [recursive tool path prediction](/process_design_simulation/recursive-tool-path-prediction.md)
- [long short-term memory](/process_design_simulation/long-short-term-memory.md)
- [convolutional neural network](/process_design_simulation/convolutional-neural-network.md)

[^R0274]: Tool path planning of consecutive free-form sheet metal stamping with deep learning (), p. 16, 17, 35, 38, 39
