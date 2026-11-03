---
type: Phenomenon
title: strain path change
description: A change in the direction of plastic straining during forming (reverse, orthogonal, or biaxial-to-uniaxial sequences) that alters subsequent yield, hardening and formability relative to monotonic loading.
tags:
- strain path change
- hardening
- anisotropy
- yield
- formability
- sheet metal
aliases:
- strain-path change
sources:
- id: R0277
  resource: /references/R0277.md
  title: Parameter Identification and Modeling of Hardening to Preserve Identical Predictions under Monotonic Loading
- id: R0283
  resource: /references/R0283.md
  title: 'Multi-strain path deformation behavior of AA6016-T4: Experiments and crystal plasticity modeling'
- id: R0284
  resource: /references/R0284.md
  title: Predicting the effect of strain path on the strain aging behaviour of Ultra-low carbon steel
- id: R0287
  resource: /references/R0287.md
  title: Strain path dependency in metal plasticity
- id: R0288
  resource: /references/R0288.md
  title: Investigation of advanced strain-path dependent material models for sheet metal forming simulations
- id: R0290
  resource: /references/R0290.md
  title: Effect of continuous and discontinuous non-proportional loadings on formability of DX54 sheet material
- id: R0291
  resource: /references/R0291.md
  title: Crystal plasticity analysis of constitutive behavior of 5754 aluminum sheet deformed along bi-linear strain paths
- id: R0295
  resource: /references/R0295.md
  title: Hardening behavior and texture evolution of TWIP steel during strain path change
- id: R0302
  resource: /references/R0302.md
  title: 'Strain path dependency in sheet metal: Experiments and models'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
A strain path change is a change in the direction of plastic straining during a forming history, such as reverse shear after prestrain, orthogonal loading, or a shift from biaxial to uniaxial straining. Most industrial forming processes involve successive strain paths that differ in orientation, and these changes alter the subsequent stress response relative to monotonic loading. The effect depends on the path, the amount of prestrain, and the material's texture and dislocation structure.

# Key facts

### Occurrence and representation
- Strain paths in sheet metal forming are non-monotonic and mostly non-proportional, so uniaxial tension cannot fully represent forming loading [^R0302]
- Continuous strain path changes, as in deep drawing, were not represented by earlier experiments, which used sharp changes with elastic unloading between modes [^R0302]
- Continuous strain path changes occur without unloading, whereas discontinuous changes involve unloading between the two paths [^R0290]
- Most industrial metal forming processes have complex deformation histories made of successive strain paths that can differ considerably in orientation; deep drawing is an example [^R0287]

### Transient hardening behaviour
- Strain-path changes such as reverse or orthogonal loading induce transient hardening that simple monotonic hardening laws cannot describe [^R0288][^R0295]
- After an abrupt change, hardening can show rapid work hardening, stagnation (plateau), softening, or resumption of hardening at larger strain, depending on path and pre-strain [^R0288]
- Transient plastic behaviour includes re-yielding, hardening stagnation and resumption of the hardening curve [^R0277]
- The plateau length after reverse loading increases with increasing pre-strain for both a mild steel and a dual phase steel [^R0288]
- For orthogonal changes, mild steel shows rapid hardening followed by softening, while dual phase steel shear flow stress does not exceed monotonic shear flow stress in the transient stage [^R0288]
- For DC06 mild steel, a sharp orthogonal change from plane strain tension to simple shear produces a shear stress overshoot above the monotonic shear curve [^R0302]
- The strain path change sensitivity of DC06 is independent of strain rate according to orthogonal shear experiments [^R0302]
- Non-proportional loading from strain path changes can change the strain hardening rate of mild steel [^R0290]

### Elastic-plastic transition
- The transition in an orthogonal change is more abrupt than in a reversed change, because newly activated slip planes carry deformation rather than released dislocation pile-ups [^R0302]
- Sharper strain path changes require more shear stress for the transition; the stress path follows the yield surface better when accumulated plastic strain during the change is small [^R0302]
- In DX54 steel the transition occurred at an effective strain of about 0.106 to 0.108 in both continuous and discontinuous tests [^R0290]
- Biaxial and plane-strain prestrained AA6016-T4 samples showed lower yield stress and a slower, smoother elastic-plastic transition under subsequent uniaxial tension [^R0283]
- Uniaxial prestrain followed by uniaxial tension gave the highest yield strength, a sharp transition and approximately linear hardening, attributed to increased dislocation density on already activated slip systems and no dislocation recombination [^R0283]

### Prestrain mode effects
- Biaxial prestrain followed by uniaxial tension gave higher strength and a more ductile response than plane-strain prestrain followed by uniaxial tension in AA6016-T4 [^R0283]
- In AA5754-O, changing from equal-biaxial prestrain to uniaxial tension decreased flow stress, which a latent-hardening crystal plasticity model reproduced while isotropic hardening predicted a slight increase [^R0291]

### Anisotropy and microstructure
- Low-misorientation dislocation cells formed in the first stage act as barriers to new slip systems on reloading, causing anisotropic response [^R0284]
- Strain path changes often activate formerly latent slip systems and may cause slip system reversals, which require anisotropic hardening to model [^R0291]
- Polycrystalline materials show large flow stress and hardening changes linked to crystallographic texture anisotropy and rearrangement of the dislocation structure during preloading [^R0295]
- The effect is strongly anisotropic and depends on the amount of prestrain [^R0287]
- In steel, rolling then tensile testing parallel to the rolling direction gives the smallest effect for small prestrains; tests at 45 degrees show a pronounced transient in work hardening, while tests at 90 degrees localise early after yielding [^R0284]
- In a TWIP steel, 9% prestrain along rolling direction was followed by reloading at 0 and 90 degrees to rolling direction [^R0295]

### Formability and modelling
- Strain path changes affect the forming limit diagram, so formability depends on strain path history [^R0283]
- Identifying parameters of a complex hardening model requires strain-path change experiments; parameter count is reduced when the isotropic part is identified separately [^R0277]
- Reverse shear tests after 10% and 30% prestrain on DP600 were used as validation data and not for parameter identification [^R0277]

# Practical guidance
- Hardening models for forming should be identified or validated with experiments that include changed strain paths, since monotonic data alone do not capture the transient response [^R0277][^R0288]
- Latent-hardening or anisotropic hardening formulations are needed where slip system activation or reversal occurs after a path change [^R0291]
- Strain path history should be considered when assessing formability, as it shifts the forming limit diagram [^R0283]

# Related concepts

- [bauschinger effect](/hardening_microstructure/bauschinger-effect.md)
- [kinematic hardening](/hardening_microstructure/kinematic-hardening.md)
- [cross hardening](/hardening_microstructure/cross-hardening.md)
- [forming limit diagram](/formability_failure/forming-limit-diagram.md)
- [transient hardening](/hardening_microstructure/transient-hardening.md)
- [non proportional loading](/plasticity/non-proportional-loading.md)
- [yield surface](/plasticity/yield-surface.md)
- [hardening model](/hardening_microstructure/hardening-model.md)
- [swift-voce hardening model](/hardening_microstructure/swift-voce-hardening-model.md)
- [teodosiu-hu hardening model](/hardening_microstructure/teodosiu-hu-hardening-model.md)
- [reverse shear test](/testing_characterisation/reverse-shear-test.md)
- [isotropic hardening parameter decoupling](/hardening_microstructure/isotropic-hardening-parameter-decoupling.md)

[^R0277]: Parameter Identification and Modeling of Hardening to Preserve Identical Predictions under Monotonic Loading (2022), p. 1, 3, 4, 7
[^R0283]: Multi-strain path deformation behavior of AA6016-T4: Experiments and crystal plasticity modeling (2022), p. 1, 7
[^R0284]: Predicting the effect of strain path on the strain aging behaviour of Ultra-low carbon steel (2022), p. 2, 3, 9, 10
[^R0287]: Strain path dependency in metal plasticity (2002), p. 2
[^R0288]: Investigation of advanced strain-path dependent material models for sheet metal forming simulations (2007), p. 3, 4, 17
[^R0290]: Effect of continuous and discontinuous non-proportional loadings on formability of DX54 sheet material (2024), p. 13, 14
[^R0291]: Crystal plasticity analysis of constitutive behavior of 5754 aluminum sheet deformed along bi-linear strain paths (2012), p. 5, 8
[^R0295]: Hardening behavior and texture evolution of TWIP steel during strain path change (2015), p. 1, 2
[^R0302]: Strain path dependency in sheet metal: Experiments and models (2009), p. 37, 39, 68, 69, 71, 74
