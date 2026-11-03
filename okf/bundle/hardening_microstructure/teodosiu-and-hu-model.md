---
type: Model
title: teodosiu and hu model
description: Physically based, strain path dependent hardening model in which dislocation structure state variables (directional and latent parts) control back stress and isotropic hardening, capturing Bauschinger effect, transient hardening and overshoot after strain path changes.
tags:
- teodosiu-hu model
- strain path sensitivity
- dislocation structure
- back stress
- bauschinger effect
- hardening model
sources:
- id: R0302
  resource: /references/R0302.md
  title: 'Strain path dependency in sheet metal: Experiments and models'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
The Teodosiu and Hu model is a physically based, strain path dependent hardening model that describes the evolution of the dislocation structure (LEDS, microbands, cell structure) from which the mechanical behaviour is deduced [^R0302]. It uses a classical yield function with back stress and isotropic hardening, where the back stress saturation value is an internal variable tied to dislocation structure [^R0302]. The model captures the Bauschinger effect, transient hardening, work hardening stagnation and overshoot after strain path changes [^R0302].

# Key facts

### Structure and variables
- Flow stress is the initial yield stress plus an isotropic term from the cellular dislocation structure plus a term from the strength of dislocation sheets weighted by a material parameter m [^R0302].
- The back stress follows an Armstrong-Frederick-like saturation law whose saturation value is an internal variable depending on the dislocation structure rather than a material parameter [^R0302].

### Strain path behaviour
- For an orthogonal strain path change with r greater than 1, the latent dislocation contribution exceeds the directional one, causing a sudden rise in the back stress saturation value and a rapid build-up of kinematic stress in the new direction, mimicking the overshoot observed experimentally [^R0302].
- The model predicts work hardening stagnation after load reversal because the directional strength stops evolving when the polarity reverses [^R0302].
- The model captures the Bauschinger effect and transient hardening in cyclic shear [^R0302].

### Accuracy limitations
- Cyclic predictions are good, but in orthogonal changes with intermediate elastic unloading the model does not fully capture the overshoot [^R0302].
- Fitting the model to orthogonal tests reduces accuracy for cyclic tests [^R0302].
- The model gives accurate stress-strain curves but needs more computation time [^R0302][^R0302].

### Parameters
- The model requires 13 material parameters: Ss, Cd, Cl, C-alpha, alpha0, Cr, Rs, Cp, np, nl, r, sigma0 and m [^R0302].
- The number of parameters can be reduced for materials with limited strain path sensitivity [^R0302].

### Computational cost
- The model requires about 10 times more processing time than conventional models in cup deep drawing simulation [^R0302].
- Strain path dependent models can deteriorate global convergence of finite element simulations, increasing calculation time [^R0302].

# Equations
- Flow stress: $f = \sigma_0 + R + m\lVert S\rVert$, where $\sigma_0$ is the initial yield stress, $R$ the isotropic hardening from the cellular structure, $m$ the weighting of the dislocation sheet strength norm $S$ [^R0302].
- Back stress evolution: $\dot{\alpha} = C_\alpha(\alpha_s N - \alpha)\dot{\bar\varepsilon}$, where $C_\alpha$ is the saturation rate, $\alpha_s$ the saturation back stress, $N$ the loading direction [^R0302].
- Isotropic hardening (Voce-type): $\dot{R} = C_r(R_s - R)\dot{\bar\varepsilon}$, where $C_r$ is the saturation rate and $R_s$ the saturation value [^R0302].
- Back stress saturation: $\alpha_s = \alpha_0 + (1-m)\sqrt{S_D^2 + r\lVert S_L\rVert^2}$, where $\alpha_0$ is the initial value, $S_D$ the directional strength, $S_L$ the latent strength, and $r$ the parameter for orthogonal path change [^R0302].

# Related concepts

- [strain path change indicator](/process_design_simulation/strain-path-change-indicator.md)
- [bauschinger effect](/hardening_microstructure/bauschinger-effect.md)
- [overshoot](/hardening_microstructure/overshoot.md)
- [levkovitch model](/hardening_microstructure/levkovitch-model.md)
- [cross hardening](/hardening_microstructure/cross-hardening.md)
- [microbands](/hardening_microstructure/microbands.md)
- [dislocation cell structure](/hardening_microstructure/dislocation-cell-structure.md)
- [kinematic hardening](/hardening_microstructure/kinematic-hardening.md)

[^R0302]: Strain path dependency in sheet metal: Experiments and models (2009), p. 9, 10, 97, 98, 99, 100, 102, 104, 105, 106, 114
