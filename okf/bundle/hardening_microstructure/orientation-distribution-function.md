---
type: Model
title: orientation distribution function
description: The orientation distribution function describes the statistical distribution (volume fraction or probability density) of crystal orientations in a polycrystal, used to represent texture.
tags:
- texture
- orientation distribution
- polycrystal
- fabric tensor
- pole figure
- x-ray diffraction
sources:
- id: R0003
  resource: /references/R0003.md
  title: Developing a physics-based model within a crystal plasticity finite element framework to analyze texture evolution and deformation heterogeneity in dual-phase steel materials
- id: R0105
  resource: /references/R0105.md
  title: Development, Implementation, and Assessment of a Continuum Model of Anisotropic Behavior of Polycrystalline Materials Due to Texture using a Second Order Structure Tensor
- id: R0405
  resource: /references/R0405.md
  title: Handbook of Flexible and Smart Sheet Forming Techniques (ed. Ajay et al.)
- id: R0407
  resource: /references/R0407.md
  title: Multiscale Modelling in Sheet Metal Forming (ed. D. Banabic)
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
The orientation distribution function (ODF) describes the statistical distribution of crystal orientations, that is, the texture, in a polycrystal. It is a function of orientation, written F(omega), f(g) or Gamma(omega) depending on the source, and it is normalised so that its integral over the sphere equals one. Its moments give the structure tensors, and it is approximated by a truncated series whose coefficients are fabric tensors.[^R0105][^R0405]

# Key facts

### Definition and representation
- The ODF describes the probability density of grain orientations and is used to represent experimental texture data.[^R0105]
- It is described as a volume fraction of crystal orientations g measured by X-ray diffraction, and it is used to represent texture.[^R0407]
- It is approximated with an infinite polynomial series in orientation vectors; truncating beyond the second term gives a density proportional to 1/(2 pi) plus a term in the second-order fabric tensor.[^R0105]
- The ODF satisfies the periodicity property F(omega)=F(-omega) and is normalised so its integral over the sphere equals one.[^R0105]

### Relation to pole figures
- A pole figure gives only partial and semi-quantitative texture information, so the ODF is needed when crystallites have more than one preferred orientation.[^R0405]
- A comprehensive description of crystallographic texture is computed from several pole figures, since a single pole figure gives only partial information.[^R0405]

### Examples and model use
- Textures were measured by X-ray diffraction, and discrete ODFs with 5000 Euler-angle orientations were sampled from continuous ODFs for the ALAMEL model.[^R0407]
- The cube component (45,0,45) dominates AA6016-T4 texture, with a Goss component (90,90,45) present in minor amounts.[^R0407]
- The ODF of the 0.49, 0.37 and 0.247 micrometre RVE models was kept consistent, with ODF deviation errors below 5%; for larger RVEs the deviation was kept below 15%.[^R0003]

# Equations
- Truncated ODF: $F(\omega) = \frac{1}{2\pi} + \frac{2}{\pi} a_{ij} f_{ij}(\omega)$, where $F(\omega)$ is the orientation distribution function, $a_{ij}$ is the second-order fabric tensor and $f_{ij}(\omega)$ is the angular basis function.[^R0105]

# Practical guidance
- Keep the ODF consistent across RVE sizes when comparing models; the notes report deviation errors below 5% for the smaller RVEs and below 15% for larger RVEs.[^R0003]

# Related concepts

- [structure tensor](/hardening_microstructure/structure-tensor.md)
- [texture](/hardening_microstructure/texture.md)
- [initial crystal orientation effect](/hardening_microstructure/initial-crystal-orientation-effect.md)
- [von Mises-Fisher concentration parameter](/hardening_microstructure/von-mises-fisher-concentration-parameter.md)
- [crystallographic texture](/hardening_microstructure/crystallographic-texture.md)
- [texture evolution](/hardening_microstructure/texture-evolution.md)
- [crystal plasticity](/plasticity/crystal-plasticity.md)

[^R0003]: Developing a physics-based model within a crystal plasticity finite element framework to analyze texture evolution and deformation heterogeneity in dual-phase steel materials (2023), p. 123, 129
[^R0105]: Development, Implementation, and Assessment of a Continuum Model of Anisotropic Behavior of Polycrystalline Materials Due to Texture using a Second Order Structure Tensor (2022), p. 26, 27
[^R0405]: Handbook of Flexible and Smart Sheet Forming Techniques (ed. Ajay et al.) (2023), p. 115
[^R0407]: Multiscale Modelling in Sheet Metal Forming (ed. D. Banabic) (2016), p. 115
