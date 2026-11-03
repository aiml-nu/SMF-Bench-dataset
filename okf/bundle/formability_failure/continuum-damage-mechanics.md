---
type: Model
title: continuum damage mechanics
description: Continuum damage mechanics models the progressive degradation of metals by distributed micro-defects using internal damage variables that reduce stiffness and load-carrying capacity.
tags:
- damage mechanics
- effective stress
- scalar damage
- softening
- localization
- plasticity coupling
sources:
- id: R0337
  resource: /references/R0337.md
  title: 'Investigation and comparative analysis of plastic instability criteria: Application to forming limit diagrams'
- id: R0407
  resource: /references/R0407.md
  title: Multiscale Modelling in Sheet Metal Forming (ed. D. Banabic)
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Continuum damage mechanics is a framework describing the mechanical degradation of materials by distributed microvoids and microcracks, represented by internal damage variables that evolve during irreversible deformation. The damage variable can be scalar or tensorial and is coupled with plasticity. Damage reduces the effective stress and stiffness, providing the softening needed for localization [^R0407][^R0337].

# Key facts

### Modelling basis
- Damage models represent the macroscopic effect of distributed microcavities and microcracks with internal state variables (damage scalars or tensors) that evolve during irreversible deformation [^R0407].
- Scalar damage variables suit isotropic damage, where microvoids and microcracks are randomly distributed; tensorial damage variables are needed for anisotropic damage [^R0407].
- In anisotropic damage, void growth and micro-shear crack mechanisms act simultaneously [^R0407].
- Lemaitre and Chaboche models rest on the concept of effective stress and the strain equivalence hypothesis and use only scalar damage variables [^R0407].
- Damage is defined as the ratio of defect surface to total surface in a representative volume, d = S_def / S [^R0337].

### Damage evolution and thresholds
- Damage is related to irreversible strain: in pure tension no damage occurs below a threshold equivalent plastic strain, and a critical damage value marks macrocrack initiation [^R0407].

### Coupling with plasticity and softening
- Coupling isotropic damage gives the softening required for localization in associative plasticity with a smooth yield surface [^R0337].
- In the Brunig-type coupled framework, plasticity is assumed to affect only the undamaged material skeleton [^R0407].

# Equations
- Effective stress with scalar damage d (d = 0 undamaged): $\sigma_{eff}=\frac{\sigma}{1-d}$ [^R0337]
- Isotropic damage variable, where $S_{def}$ is defect surface and $S$ is total surface in a representative volume: $d=\frac{S_{def}}{S}$ [^R0337]
- Damaged elastic law, where $\sigma$ is Cauchy stress, $E$ is Young's modulus, $D$ is scalar damage in [0,1), and $\varepsilon^e$ is elastic strain: $\sigma = E(1-D)\varepsilon^e$ [^R0407]. In this Lemaitre-type law the Cauchy stress equals the effective stress scaled by $(1-D)$, so damage reduces the effective elastic stiffness [^R0407].

# Practical guidance
- Use scalar damage variables for isotropic damage and tensorial variables when damage is anisotropic [^R0407].

# Related concepts

- [damage variable](/formability_failure/damage-variable.md)
- [strain localization](/formability_failure/strain-localization.md)
- [lemaitre damage law](/hardening_microstructure/lemaitre-damage-law.md)
- [gurson model](/formability_failure/gurson-model.md)
- [void volume fraction](/formability_failure/void-volume-fraction.md)
- [anisotropic damage](/formability_failure/anisotropic-damage.md)
- [effective stress](/plasticity/effective-stress.md)
- [plastic deformation gradient multiplicative decomposition](/plasticity/plastic-deformation-gradient-multiplicative-decomposition.md)

[^R0337]: Investigation and comparative analysis of plastic instability criteria: Application to forming limit diagrams (2014), p. 3, 5
[^R0407]: Multiscale Modelling in Sheet Metal Forming (ed. D. Banabic) (2016), p. 312, 313, 334, 335, 336, 341
