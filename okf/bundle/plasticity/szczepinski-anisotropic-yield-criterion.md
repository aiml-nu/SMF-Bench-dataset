---
type: Model
title: szczepinski anisotropic yield criterion
description: An anisotropic yield criterion extending von Mises and Hill models with linear stress terms, used to represent deformation-induced anisotropy and the Bauschinger effect and fitted to experimental yield points by least squares.
tags:
- yield criterion
- anisotropy
- bauschinger effect
- least squares
- yield surface
sources:
- id: R0098
  resource: /references/R0098.md
  title: Experimental identification of CP-Cu yield surface and its evolution due to complex loading pre-deformation
- id: R0100
  resource: /references/R0100.md
  title: Yield Surface Identification of Functional Materials and Its Evolution Reflecting Deformation History under Complex Loadings
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
The Szczepinski anisotropic yield criterion is an anisotropic yield condition that extends the von Mises and Hill models with linear stress terms. It is designed to capture deformation-induced anisotropy and the Bauschinger effect. In the thesis it is simplified for axial-shear stress space and fitted to experimental yield points by least squares.

# Key facts

### Formulation and scope
- Extends the von Mises and Hill models by adding linear stress terms, allowing it to capture deformation-induced anisotropy and the Bauschinger effect. [^R0098][^R0100]
- Accounts for the Bauschinger effect and anisotropy. [^R0098]
- Used in the thesis in a form simplified for axial-shear stress space. [^R0098]

### Fitting and performance
- Yield surfaces were computed from experimental yield points by fitting the criterion with least squares. [^R0100]
- Fitting errors were small for the as-received state (1.95E-01) and for all pre-deformed states (about 0.07 to 0.16), indicating good representation of the yield points. [^R0098]

# Practical guidance
- Fit the criterion to experimental yield points using least squares to obtain yield surfaces. [^R0100]

# Related concepts

- [yield surface](/plasticity/yield-surface.md)
- [bauschinger effect](/hardening_microstructure/bauschinger-effect.md)
- [huber-von mises criterion](/plasticity/huber-von-mises-criterion.md)
- [yield criterion](/plasticity/yield-criterion.md)
- [anisotropy](/plasticity/anisotropy.md)

[^R0098]: Experimental identification of CP-Cu yield surface and its evolution due to complex loading pre-deformation (2025), p. 10
[^R0100]: Yield Surface Identification of Functional Materials and Its Evolution Reflecting Deformation History under Complex Loadings (2025), p. 86, 87
