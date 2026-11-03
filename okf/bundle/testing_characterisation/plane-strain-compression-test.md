---
type: Test Method
title: plane strain compression test
description: 'Plane strain compression test: a strip or thin specimen compressed between platens with lateral flow restricted, used to obtain flow stress versus strain and study friction and metal flow.'
tags:
- plane strain
- compression test
- flow stress
- strain hardening
- friction
- sheet metal
sources:
- id: R0109
  resource: /references/R0109.md
  title: Strengthening nanostructured metals through dynamic recovery
- id: R0317
  resource: /references/R0317.md
  title: 'Applied Metal Forming: Including FEM Analysis'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
The plane strain compression test compresses a strip-like specimen between parallel platens while lateral flow is restricted, so that deformation approximates plane strain. It is a technological test used to study friction and metal flow. It is suited to thin samples and yields effective stress versus effective strain over a broad strain range, including stable plastic flow for low-hardening materials. [^R0317][^R0109]

# Key facts

### Test conditions
- Ideal plane strain requires a specimen of large breadth relative to thickness so that the breadth does not change. [^R0317]
- The neutral plane is the transverse mid-plane that stays fixed while material on either side flows laterally. [^R0317]
- In the reference experiments on AA 6082 at room temperature with graphite lubrication, strain rate was held at 10 1/s. [^R0317]

### Suitability
- Plane strain compression is appropriate for thin samples and allows stable plastic deformation of materials with low hardening. [^R0109]
- It gives effective stress versus effective strain over a broader strain range. [^R0109]

### Strain hardening
- The strain hardening parameter is defined as the derivative of effective stress with respect to effective strain. [^R0109]

# Equations
- $\Theta = \frac{\partial \sigma}{\partial \varepsilon}$, where $\Theta$ is the strain hardening parameter, $\sigma$ is effective stress and $\varepsilon$ is effective strain. [^R0109]

# Related concepts

- [strain hardening](/hardening_microstructure/strain-hardening.md)
- [flow stress](/plasticity/flow-stress.md)
- [friction factor](/tribology/friction-factor.md)
- [inverse modeling](/process_design_simulation/inverse-modeling.md)
- [dead zone](/process_design_simulation/dead-zone.md)
- [shear cross](/process_design_simulation/shear-cross.md)

[^R0109]: Strengthening nanostructured metals through dynamic recovery (2025), p. 4
[^R0317]: Applied Metal Forming: Including FEM Analysis (2010), p. 46, 47, 48
