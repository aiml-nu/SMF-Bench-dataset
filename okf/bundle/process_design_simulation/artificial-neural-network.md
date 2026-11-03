---
type: Model
title: artificial neural network
description: A data-driven, nonlinear learning model trained on experimental or finite element data to predict sheet metal forming outcomes such as FLDs, springback and die life without modelling the underlying physics.
tags:
- neural network
- springback
- fld
- machine learning
- backpropagation
- sheet metal
sources:
- id: R0059
  resource: /references/R0059.md
  title: Prediction of forming limit diagrams for steel sheets with an artificial neural network and comparison with empirical and theoretical models
- id: R0397
  resource: /references/R0397.md
  title: Springback Analysis in Bending Through Finite Element Method Based Artificial Neural Networks
- id: R0402
  resource: /references/R0402.md
  title: AI Applications in Sheet Metal Forming (eds. S. Kumar, H.M.A. Hussein)
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
An artificial neural network (ANN) is a nonlinear input-output model made of interconnected artificial neurons that learns from examples. In sheet metal forming it is used as a data-driven model that maps process or material inputs to outputs such as FLC parameters, FLDs, springback angle or die life, without explicitly modelling the underlying physics. It is trained on finite element or experimental data so that outcomes can be predicted quickly, replacing many costly simulations [^R0397][^R0402].

# Key facts

### Structure and training
- A multi-layer network has an input layer, hidden layers and an output layer [^R0397].
- Feedforward networks trained with backpropagation on FE data were used to predict springback in air, V-die and wipe bending [^R0397].
- The thesis ANN is a multilayer feed-forward network with log-sigmoid transfer functions, trained by supervised backpropagation using Levenberg-Marquardt and mean squared error [^R0397].
- Three learning types exist: supervised (error-based), reinforced and unsupervised [^R0397].
- Trained with backpropagation, a network can capture highly nonlinear relationships between design parameters, reducing one-by-one finite element simulations [^R0402].

### Springback applications
- Air bending ANN models used two inputs, sheet thickness and bending angle, and predicted springback angle [^R0397].
- Air bending ANN predictions differed from experiment by 0.48% to 4.86% relative error [^R0397].
- Air bending ANN with 8 or 10 hidden layers predicted springback with relative errors below 1.60 percent and 3.33 percent respectively [^R0397].
- V-die bending ANN with 5 hidden layers predicted an extrapolated 93.5 degree angle with 0.55 percent error [^R0397].
- Wipe bending ANN predictions had errors between 0.47 and 3.05 percent across two training sets [^R0397].

### FLD and FLC applications
- The FLC ANN used six inputs (thickness, yield strength, UTS, strength coefficient, strain hardening exponent, uniform elongation) and three outputs (beta minus, beta plus, FLC0), with a 6-15-22-3 structure [^R0059].
- Training used 70% of the data for training and 15% each for testing and validation; the data set comprised 29 steel data pairs [^R0059].
- The final overall regression R-value was 0.99995, and the ANN predicted FLC0 of DC01 with a 3.4% difference from experiment [^R0059].

### Die life application
- For die life prediction, data were split two-thirds for training and one-third for testing, using a three-layer network, Levenberg-Marquardt backpropagation, sigmoid activation and max-min normalization [^R0402].
- More than 250 sets of process parameter data were used to train the die life network [^R0402].

### Data preparation and generalisation
- Input and output data were normalised to [0.01, 0.99] to avoid mixed sign and large-magnitude problems and to speed learning [^R0059].
- Accuracy increases with a larger ratio of training inputs to testing inputs; a network with fewer independent parameters converges faster [^R0397].
- Training with more samples needs fewer hidden layers [^R0397].
- Over-fitting (memorisation) is indicated when training error is low but error on new inputs is high; too many neurons reduces generalisation [^R0059].
- The network should not be over-trained; this is checked by trial-and-error sensitivity perturbation during development [^R0397].
- Extrapolation beyond the training range is possible for V-die bending if training inputs are robust and the training set is large enough [^R0397].

# Equations
- Net input to neuron $j$: $\text{Net}_j=\sum_i X_i W_i$, where $X_i$ are inputs and $W_i$ their weights [^R0402].
- Sigmoid output: $\text{Output}_j=\frac{1}{1+e^{-\text{net}_j}}$, where $\text{net}_j$ is the net input of neuron $j$ [^R0402].
- Min-max normalisation: $X_{new}=\frac{X-X_{min}}{X_{max}-X_{min}}(upper-lower)+lower$, scaling $X$ into the range between $lower$ and $upper$ [^R0059]. A simpler form is $V'=\frac{V-\min(v)}{\max(v)-\min(v)}$ [^R0402].
- Mean squared error: $MSE=\frac{1}{N}\sum_{i=1}^{N}(y_i-z_i)^2$, where $y_i$ is the prediction and $z_i$ the target over $N$ outputs [^R0059]. Over $Q$ patterns and $K$ outputs: $MSE=\frac{1}{QK}\sum_{q=1}^{Q}\sum_{k=1}^{K}[d_k(q)-y_k(q)]^2$, where $d_k$ is the desired and $y_k$ the network output [^R0397].
- Output error: $\text{Error}=\frac{1}{2}\sum_j (d_j-O_j)^2$, where $d_j$ is desired and $O_j$ actual output of output neuron $j$ [^R0397].
- Regression coefficient: $R=\frac{n\sum x_i y_i-(\sum x_i)(\sum y_i)}{\sqrt{n\sum x_i^2-(\sum x_i)^2}\sqrt{n\sum y_i^2-(\sum y_i)^2}}$, correlating experimental values $x_i$ with predictions $y_i$ [^R0059].

# Practical guidance
- Normalise inputs and outputs to a bounded range before training to avoid mixed-sign and large-magnitude problems [^R0059][^R0402].
- Split data so the training set is large relative to the test set, since accuracy grows with the training to testing ratio [^R0397].
- Monitor for over-fitting by comparing training error with error on new inputs, and avoid too many neurons [^R0059].
- Check for over-training with sensitivity perturbation tests [^R0397].

# Related concepts

- [springback](/springback_residual/springback.md)
- [finite element analysis](/process_design_simulation/finite-element-analysis.md)
- [backpropagation](/process_design_simulation/backpropagation.md)
- [sensitivity analysis](/process_design_simulation/sensitivity-analysis.md)
- [forming limit diagram](/formability_failure/forming-limit-diagram.md)
- [air bending](/tooling_equipment/air-bending.md)
- [finite element modelling of sheet bending](/process_design_simulation/finite-element-modelling-of-sheet-bending.md)
- [levenberg-marquardt algorithm](/process_design_simulation/levenberg-marquardt-algorithm.md)
- [finite element method](/process_design_simulation/finite-element-method.md)
- [die life](/tooling_equipment/die-life.md)

[^R0059]: Prediction of forming limit diagrams for steel sheets with an artificial neural network and comparison with empirical and theoretical models (2024), p. 1, 10, 11, 12, 13, 17, 18, 21, 23
[^R0397]: Springback Analysis in Bending Through Finite Element Method Based Artificial Neural Networks (2013), p. 1, 5, 6, 40, 44, 52, 54, 55, 63, 68, 69, 70, 71, 89, 91
[^R0402]: AI Applications in Sheet Metal Forming (eds. S. Kumar, H.M.A. Hussein) (2017), p. 218, 219, 224, 225
