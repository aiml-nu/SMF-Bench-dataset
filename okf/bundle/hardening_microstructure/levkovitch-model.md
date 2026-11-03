---
type: Model
title: levkovitch model
description: 'Levkovitch model: a phenomenological combined isotropic, kinematic and distortional hardening model that captures cross-hardening and overshoot after orthogonal strain path changes.'
tags:
- levkovitch model
- distortional hardening
- cross-hardening
- kinematic hardening
- yield surface
- sheet metal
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
The Levkovitch model is a phenomenological constitutive model combining isotropic, kinematic and distortional hardening. Distortion of the yield surface in the latent loading direction produces cross-hardening and the overshoot observed after orthogonal strain path changes. The notes recommend it for further development.[^R0302]

# Key facts

### Formulation
- The model uses Swift isotropic hardening and Armstrong-Frederick kinematic hardening, with a Hill'48 yield criterion adapted by a fourth order distortion tensor H.[^R0302]
- Setting the directional distortion saturation value to zero makes the distortion act only in the latent direction, so monotonic and cyclic behaviour is governed by isotropic and kinematic hardening alone.[^R0302]
- The model uses decoupled distortional hardening for orthogonal strain path changes and kinematic hardening for reversed loading.[^R0302]

### Strain path change behaviour
- After an orthogonal strain path change the previously latent distortion becomes directional, the stress reaches a distorted part of the yield surface, and the flow stress rises to describe cross-hardening. Afterwards the directional distortion decays, giving softening after the overshoot.[^R0302]

### Performance
- The model is computationally more economic than the Teodosiu and Hu model but its predictions are less accurate for cyclic loading. Fitting for orthogonal changes gives a poor description of cyclic behaviour.[^R0302]
- In the cross die simulation the model needed about 6 times the CPU time of the classical model but gave the best force displacement prediction.[^R0302]

# Equations
- Distorted Hill'48 yield function: $\sigma_{eq} = \sqrt{\sigma' : (M + H) : \sigma'} - \sigma_f$[^R0302], where $\sigma'$ is the deviatoric stress, $M$ the initial Hill tensor, $H$ the distortion tensor and $\sigma_f$ the flow stress.
- Evolution of distortion: $\dot{H} = C_d(H^s_d - H_D)N\otimes N\dot{\bar\varepsilon} + C_l(H^s_l(I - N\otimes N) - H_L)\dot{\bar\varepsilon}$[^R0302], where $H_D$ is the directional distortion part, $H_L$ the latent distortion part, $H^s_d$ and $H^s_l$ their saturation values, $C_d$ and $C_l$ rate constants, $N$ the loading direction, $I$ the identity tensor and $\dot{\bar\varepsilon}$ the equivalent plastic strain rate.[^R0302]

# Practical guidance
- The notes recommend the model for development.[^R0302]
- Choose it when cross-hardening and overshoot after orthogonal path changes matter, accepting higher CPU cost than the classical model.[^R0302]
- For cyclic loading, the notes suggest the Teodosiu and Hu model may be more accurate, because Levkovitch is less accurate there.[^R0302]

# Related concepts

- [teodosiu and hu model](/hardening_microstructure/teodosiu-and-hu-model.md)
- [cross hardening](/hardening_microstructure/cross-hardening.md)
- [overshoot](/hardening_microstructure/overshoot.md)
- [strain path change indicator](/process_design_simulation/strain-path-change-indicator.md)
- [teodosiu-hu model](/hardening_microstructure/teodosiu-hu-model.md)
- [distortional hardening](/hardening_microstructure/distortional-hardening.md)
- [strain path dependency](/plasticity/strain-path-dependency.md)

[^R0302]: Strain path dependency in sheet metal: Experiments and models (2009), p. 106, 107, 108, 114, 118, 139, 142, 143
