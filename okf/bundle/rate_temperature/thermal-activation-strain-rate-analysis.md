---
type: Model
title: thermal activation strain rate analysis
description: Analysis relating flow stress to strain rate through thermally activated dislocation overcoming of obstacles via an activation volume.
tags: []
sources:
- id: R0374
  resource: /references/R0374.md
  title: High strain rate properties of metals and alloys
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Analysis relating flow stress to strain rate through thermally activated dislocation overcoming of obstacles via an activation volume.

# Key facts

- The reciprocal activation volume increases with the inverse square root of grain size, which gives a higher strain rate sensitivity for nanograin fcc and hcp metals.[^R0374]
- In thermally activated flow the activation volume is inversely proportional to the thermal stress component.[^R0374]
- The Z-A equation with constants from other measurements gave reasonable fit to copper flow stress at lower strain rates, while at high strain rates a transition to a lower limiting dislocation activation area was observed.[^R0374]
- The strain rate sensitivity in the stress-natural log of strain rate form gave a mean value of about 17.6 GPa for copper, much greater than the value from the shock model of about 0.506 GPa.[^R0374]

# Equations

- $V^* = \frac{k_B T \ln(\dot{\varepsilon}/\dot{\varepsilon}_0)}{\partial\tau^*/\partial\ln\dot{\varepsilon}}$ — Activation volume V*: k_B Boltzmann constant, T temperature, tau* thermal shear stress component, strain rate ratio logarithm.[^R0374]
- $\frac{\partial \sigma}{\partial \ln \dot\varepsilon}\Big|_T = \sigma$ — Strain rate sensitivity form used for comparison; the partial derivative of flow stress with respect to natural logarithm of strain rate at constant temperature.[^R0374]

# Related concepts

- [strain rate sensitivity](/rate_temperature/strain-rate-sensitivity.md)
- [zerilli-armstrong constitutive model](/process_design_simulation/zerilli-armstrong-constitutive-model.md)
- [dislocation drag](/rate_temperature/dislocation-drag.md)
- [dislocation generation](/hardening_microstructure/dislocation-generation.md)
- [flow stress](/plasticity/flow-stress.md)

[^R0374]: High strain rate properties of metals and alloys (2008), p. 5, 8, 9, 15, 17
