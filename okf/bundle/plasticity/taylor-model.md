---
type: Model
title: taylor model
description: Fully constrained polycrystal plasticity model in which every grain undergoes the macroscopic deformation and active glide minimises deformation work, used to predict texture-dependent plastic behaviour such as R values.
tags:
- taylor model
- crystal plasticity
- polycrystal
- texture
- r-value
- homogenisation
aliases:
- Taylor model
sources:
- id: R0044
  resource: /references/R0044.md
  title: 'Formability of Metallic Materials: Plastic Anisotropy, Formability Testing, Forming Limits (front matter)'
- id: R0065
  resource: /references/R0065.md
  title: Effect of Texture Components on the Lankford Parameters in Ferritic Stainless Steel Sheets
- id: R0094
  resource: /references/R0094.md
  title: 'Microstructure-based Description of the Deformation of Metals: Theory and Application'
- id: R0407
  resource: /references/R0407.md
  title: Multiscale Modelling in Sheet Metal Forming (ed. D. Banabic)
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
The Taylor model is a fully constrained polycrystal plasticity model in which every crystal undergoes the same deformation as the polycrystal. The active glide combination in each grain is chosen to minimise deformation work, and the monocrystal Taylor factor acts as the plastic potential. It is used to relate grain-level slip to macroscopic deformation of a textured aggregate. [^R0407][^R0044]

# Key facts

### Assumptions and limitations
- Uniform strain is assumed among all grains, grain shape and neighbourhood are ignored, and stress equilibrium is generally violated. [^R0094]
- The model generally overestimates polycrystalline strength and the rate of texture evolution; grain-cluster models relax these constraints. [^R0094]

### Taylor factor
- The monocrystal Taylor factor M is the plastic potential, so deformation work per step is dW = dgamma * s0 * M. [^R0407]
- For a given texture, the polycrystal Taylor factor is the orientation average of the single-crystal factor weighted by the texture function. [^R0407]
- fcc and bcc metals with the same texture have the same polycrystal Taylor factor, so their r-values and yield loci coincide for small deformations. [^R0407]

### Application to R values
- The Taylor model computes in-plane R(alpha) variation from sheet texture, with the contraction ratio q chosen as the value minimising the Taylor factor M(q) for tensile deformation. [^R0065]
- Texture-based Taylor predictions of R values closely matched experimental R values for both ferritic stainless steel samples. [^R0065]
- The predicted absolute Delta R was slightly higher than measured, which the source attributes to coarse 45 degree test sampling. [^R0065]

# Equations
- $dW = d\gamma\, s_0\, M$, where $dW$ is the deformation work in a step, $d\gamma$ the equivalent shear increment, $s_0$ the critical resolved shear stress, and $M$ the Taylor factor. [^R0407]
- $M(e_{ij}) = \int_g M(e_{ij};g)\, f(g)\, dg$, where $M(e_{ij})$ is the polycrystal Taylor factor, $M(e_{ij};g)$ the single-crystal factor for orientation $g$, and $f(g)$ the texture function. [^R0407]
- $R = -D_{22}/D_{33}$, where $D_{22}$ and $D_{33}$ are strain rate components; R is determined from the contraction ratio $q$ (with $0 \le q \le 1$) at the minimum of $M(q)$. [^R0065]

# Practical guidance
- Use the Taylor model with a texture-based prediction of R values, choosing q at the minimum of the Taylor factor for tensile deformation. [^R0065]
- Expect overestimated strength and texture evolution rate when using the fully constrained assumption, and consider grain-cluster models where this matters. [^R0094]

# Related concepts

- [crystallographic texture](/hardening_microstructure/crystallographic-texture.md)
- [crystal plasticity](/plasticity/crystal-plasticity.md)
- [lankford parameter](/plasticity/lankford-parameter.md)
- [texture component](/hardening_microstructure/texture-component.md)
- [mean field homogenization](/process_design_simulation/mean-field-homogenization.md)
- [grain cluster model](/process_design_simulation/grain-cluster-model.md)
- [texture](/hardening_microstructure/texture.md)
- [schmid law](/plasticity/schmid-s-law.md)
- [r-value](/plasticity/r-value.md)
- [yield locus](/plasticity/yield-locus.md)

[^R0044]: Formability of Metallic Materials: Plastic Anisotropy, Formability Testing, Forming Limits (front matter) (2000), p. 8
[^R0065]: Effect of Texture Components on the Lankford Parameters in Ferritic Stainless Steel Sheets (2012), p. 5
[^R0094]: Microstructure-based Description of the Deformation of Metals: Theory and Application (2011), p. 7, 8
[^R0407]: Multiscale Modelling in Sheet Metal Forming (ed. D. Banabic) (2016), p. 72, 73, 75, 77, 83
