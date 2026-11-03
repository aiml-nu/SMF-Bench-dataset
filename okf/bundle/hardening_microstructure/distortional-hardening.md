---
type: Phenomenon
title: distortional hardening
description: Distortional hardening is the change of yield surface shape (flattening, sharpening, distortion) with deformation history, distinct from its translation or uniform expansion.
tags:
- distortional hardening
- yield surface
- plasticity
- anisotropy
- texture evolution
- constitutive modelling
aliases:
- distortion hardening
sources:
- id: R0105
  resource: /references/R0105.md
  title: Development, Implementation, and Assessment of a Continuum Model of Anisotropic Behavior of Polycrystalline Materials Due to Texture using a Second Order Structure Tensor
- id: R0108
  resource: /references/R0108.md
  title: 'On the thermodynamically consistent modeling of distortional hardening: A novel generalized framework'
- id: R0299
  resource: /references/R0299.md
  title: Deep learning predicts path-dependent plasticity
- id: R0302
  resource: /references/R0302.md
  title: 'Strain path dependency in sheet metal: Experiments and models'
- id: R0407
  resource: /references/R0407.md
  title: Multiscale Modelling in Sheet Metal Forming (ed. D. Banabic)
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Distortional hardening is the change of the yield surface shape, such as flattening or sharpening with respect to the plastic flow direction, rather than only its size or position. It is separate from isotropic expansion and kinematic translation. The change is usually attributed to texture evolution, grain rotation and elongation during deformation.[^R0108][^R0407][^R0299]

# Key facts

### Origin and need
- Distortional hardening is needed when texture evolution or grain rotation and elongation distort the macroscopic yield surface, which isotropic and kinematic hardening alone cannot capture.[^R0108]
- Yield locus shape change due to texture evolution (distortional or textural hardening) is as important as the initial yield locus shape in determining formability on the right side of the FLD.[^R0407]
- Nonsymmetric filler geometry in a composite RVE with elliptical rubber fillers in an aluminium matrix distorts the macroscopic yield surface and makes the response anisotropic even though the constituents are isotropic.[^R0299]

### Behaviour
- Yield surfaces after different loading paths can be distorted, shrink or expand, and rotate, depending on the deformation history.[^R0299]
- Lopes et al. observed distortion hardening in uniaxial and shear testing of rolled aluminum sheets, along with rotational hardening that depends on specimen orientation to the rolling direction.[^R0105]
- Some researchers argue distortion hardening can be independent of kinematic hardening, which the structure-tensor approach allows.[^R0105]

### Modelling
- Most distortional hardening models share an Armstrong-Frederick-type evolution equation for a fourth-order tensor describing the plastic material symmetry.[^R0108]
- Many earlier models use one evolution equation for both dynamic and latent hardening, which implies a coupling that disagrees with many experiments.[^R0108]
- Deep-learning plasticity laws were shown to predict distortional hardening within 0.5% error.[^R0299]

### Application
- The distortional model describes H340LAD better than the other two models compared and gives more uniform equivalent plastic strain in the cross die, with more strain at the arm corners.[^R0302]

# Practical guidance
- Use a distortional model when texture evolution or grain rotation is expected to distort the yield surface beyond what isotropic and kinematic hardening can represent.[^R0108]

# Related concepts

- [isotropic hardening](/hardening_microstructure/isotropic-hardening.md)
- [yield surface](/plasticity/yield-surface.md)
- [anisotropic yield surface](/plasticity/anisotropic-yield-surface.md)
- [structure tensor](/hardening_microstructure/structure-tensor.md)
- [dynamic hardening](/hardening_microstructure/dynamic-hardening.md)
- [latent hardening](/hardening_microstructure/latent-hardening.md)
- [kinematic hardening](/hardening_microstructure/kinematic-hardening.md)
- [plasticity theory](/plasticity/plasticity-theory.md)
- [levkovitch model](/hardening_microstructure/levkovitch-model.md)
- [cross hardening](/hardening_microstructure/cross-hardening.md)
- [crystallographic texture](/hardening_microstructure/crystallographic-texture.md)
- [yield locus](/plasticity/yield-locus.md)

[^R0105]: Development, Implementation, and Assessment of a Continuum Model of Anisotropic Behavior of Polycrystalline Materials Due to Texture using a Second Order Structure Tensor (2022), p. 2, 4
[^R0108]: On the thermodynamically consistent modeling of distortional hardening: A novel generalized framework (2014), p. 3, 4
[^R0299]: Deep learning predicts path-dependent plasticity (2019), p. 1, 3, 4
[^R0302]: Strain path dependency in sheet metal: Experiments and models (2009), p. 127, 136, 137
[^R0407]: Multiscale Modelling in Sheet Metal Forming (ed. D. Banabic) (2016), p. 271
