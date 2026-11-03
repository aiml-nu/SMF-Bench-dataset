---
type: Model
title: self-compensated model
description: A modification of advanced hardening models that replaces the isotropic hardening part with a term cancelling kinematic contributions under monotonic loading, so monotonic predictions match a chosen isotropic model.
tags:
- hardening
- kinematic hardening
- isotropic hardening
- self-compensation
- parameter identification
- constitutive model
aliases:
- self-compensated hardening model
sources:
- id: R0277
  resource: /references/R0277.md
  title: Parameter Identification and Modeling of Hardening to Preserve Identical Predictions under Monotonic Loading
- id: R0294
  resource: /references/R0294.md
  title: Strain-path dependent hardening models with rigorously identical predictions under monotonic loading
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
A self-compensated model is an advanced hardening formulation that adds a self-compensation term to combined or microstructure-based models. Under monotonic loading the kinematic contributions are cancelled so that predictions become identical to a chosen isotropic model. The approach was applied to combined (Chaboche) and Teodosiu-Hu type models.[^R0294]

# Key facts

### Monotonic behaviour
- Self-compensated versions of the Chaboche and Teodosiu-Hu models give monotonic predictions rigorously identical to the chosen isotropic Swift-Voce model.[^R0294]
- Monotonic predictions are fixed by the isotropic part alone.[^R0294]
- With the proposed self-compensated identification approach, the monotonic shear test is described identically to the reference fit.[^R0277]
- If significant differences appear between models under monotonic loading with this approach, the difference indicates that the material model truly affects results and should be examined with care.[^R0277]

### Identification
- Isotropic parameters can be identified first from monotonic tests and then fixed, with the remaining parameters identified separately against reverse and sequential tests.[^R0294]

### Reverse loading and implementation
- The self-compensated models did not lose reverse-loading accuracy; the Teodosiu-Hu version nearly reproduced all experimental curves for DP600.[^R0294]
- Reverse shear accuracy stays similar with this approach.[^R0277]
- Self-compensation is implemented with rate equations, so the isotropic part can be supplied in tabular form and any model can be compensated non-intrusively in FE codes.[^R0294]

# Equations
- Tensile flow stress under monotonic loading in the uncompensated model: $\sigma_{t}=R+P^{*}$, where $\sigma_{t}$ is the tensile flow stress, $R$ is the yield surface size and $P^{*}$ is the tensile component of the backstress.[^R0294]
- Self-compensated yield surface size: $R=\sigma_{t}-P^{*}$, where $\sigma_{t}$ is the apparent monotonic flow stress from the isotropic model and $P^{*}$ is the kinematic self-compensating term.[^R0294]

# Related concepts

- [combined hardening](/hardening_microstructure/combined-hardening.md)
- [parameter identification](/testing_characterisation/parameter-identification.md)
- [isotropic hardening](/hardening_microstructure/isotropic-hardening.md)
- [kinematic hardening](/hardening_microstructure/kinematic-hardening.md)
- [monotonic loading](/testing_characterisation/monotonic-loading.md)

[^R0277]: Parameter Identification and Modeling of Hardening to Preserve Identical Predictions under Monotonic Loading (2022), p. 6
[^R0294]: Strain-path dependent hardening models with rigorously identical predictions under monotonic loading (2021), p. 1, 6, 7, 8, 9
