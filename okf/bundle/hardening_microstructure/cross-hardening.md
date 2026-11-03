---
type: Phenomenon
title: cross hardening
description: Cross hardening is the change in flow stress or yield stress in a direction orthogonal to a previous loading direction, arising after a strain-path change.
tags:
- cross hardening
- strain path change
- mild steel
- dc06
- yield surface
- hardening models
aliases:
- cross-hardening
sources:
- id: R0108
  resource: /references/R0108.md
  title: 'On the thermodynamically consistent modeling of distortional hardening: A novel generalized framework'
- id: R0277
  resource: /references/R0277.md
  title: Parameter Identification and Modeling of Hardening to Preserve Identical Predictions under Monotonic Loading
- id: R0302
  resource: /references/R0302.md
  title: 'Strain path dependency in sheet metal: Experiments and models'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Cross hardening is the change of the yield or flow stress in a direction orthogonal to the prior loading direction, caused by a strain-path change. It is a transient effect seen after an orthogonal strain-path change, and it can be hardening or softening depending on the loading case. Advanced hardening models with decoupled dynamic and latent evolution are used to describe it.

# Key facts

### Observed behaviour
- For DC06, an orthogonal strain path change produces a significant stress overshoot in the new loading direction, after which the stress drops back toward the monotonic hardening curve [^R0302]
- A sufficiently sharp continuous orthogonal strain path change gives the same overshoot as an intermediate unloading case, while a gradual transition approaches the monotonic curve gradually [^R0302]
- The cross-hardening effect in DC06 is independent of whether intermediate elastic unloading is applied [^R0302]

### Material dependence
- Mild steel shows a cross-hardening effect in orthogonal strain path tests, whereas aluminium AA5182 does not; its shear stress slowly converges to the monotonic shear curve [^R0302]

### Modelling
- Cross hardening is the hardening or softening of the orthogonal direction when the yield surface is loaded uniaxially; decoupled dynamic and latent hardening models capture it more realistically [^R0108]
- More complex hardening models were proposed to describe transient phenomena such as hardening stagnation and cross-hardening [^R0277]
- The transient effect after a strain-path change is what more complex advanced hardening models try to describe [^R0277]

# Related concepts

- [strain path change](/hardening_microstructure/strain-path-change.md)
- [latent hardening](/hardening_microstructure/latent-hardening.md)
- [dynamic hardening](/hardening_microstructure/dynamic-hardening.md)
- [hardening model](/hardening_microstructure/hardening-model.md)
- [strain path dependency](/plasticity/strain-path-dependency.md)
- [orthogonal strain path change](/plasticity/orthogonal-strain-path-change.md)
- [overshoot](/hardening_microstructure/overshoot.md)

[^R0108]: On the thermodynamically consistent modeling of distortional hardening: A novel generalized framework (2014), p. 3, 4
[^R0277]: Parameter Identification and Modeling of Hardening to Preserve Identical Predictions under Monotonic Loading (2022), p. 1
[^R0302]: Strain path dependency in sheet metal: Experiments and models (2009), p. 68, 78, 142
