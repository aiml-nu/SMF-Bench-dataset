---
type: Model
title: structure tensor
description: Second-order orientation tensor a_ij, the ODF moment carrying texture anisotropy in a continuum model, whose evolution is driven by plastic deformation.
tags:
- texture
- orientation tensor
- odf
- anisotropy
- closure
- plasticity
sources:
- id: R0105
  resource: /references/R0105.md
  title: Development, Implementation, and Assessment of a Continuum Model of Anisotropic Behavior of Polycrystalline Materials Due to Texture using a Second Order Structure Tensor
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
The structure tensor is a second-order orientation tensor a_ij that serves as the moment of the orientation distribution function (ODF) of grain orientations, used to carry texture information in a continuum model [^R0105]. It is obtained by truncating an ODF to second order and represents the evolving anisotropy of the material [^R0105][^R0105]. Because crystal reorientation changes the texture during deformation, its evolution must be described by a rate equation [^R0105].

# Key facts

### Definition and computation
- The second-order structure tensor is the integral over the orientation distribution of the deviatoric dyad of the orientation vector, so experimental orientation data identify a second-rank tensor describing texture [^R0105].
- The second-order orientation tensor is the truncation to second order of an ODF, and its temporal evolution follows from the closure properties of that truncation [^R0105].

### Properties
- The structure tensor satisfies normalization a_ii = 1 and is symmetric [^R0105].

### Closure
- A hybrid closure approximation combining linear and quadratic closures is recommended, since linear closure is exact for random orientations and quadratic closure is exact for highly aligned orientations [^R0105].

### Evolution
- The tensor must be updated during deformation because crystal reorientation changes the texture, so an evolution equation for it is needed [^R0105].
- Its evolution is governed by a rate equation with a fitted parameter lambda_g that controls how fast the tensor approaches alignment with the plastic deformation direction [^R0105][^R0105].

# Equations
- Structure tensor as ODF moment: $a_{ij}=\int \Gamma(\omega)\left(\omega_i\omega_j-\tfrac{1}{3}\delta_{ij}\right)d\omega$, where $\Gamma(\omega)$ is the orientation distribution, $\omega$ the grain orientation unit vector, and $\delta_{ij}$ the Kronecker delta [^R0105].
- Objective rate of the structure tensor: $\overset{\circ}{a}= \dot{a}-w^e a+a w^e = \lambda_g\left(a d^p + d^p a + \tfrac{2}{3} d^p\right) + \tfrac{2}{3}\lambda_g (a:d^p) I - 2\lambda_g [B:d^p]$, where $a$ is the structure tensor, $\lambda_g$ a fitted parameter, $d^p$ the plastic rate of deformation, $w^e$ the elastic spin, $B$ the fourth-order orientation tensor, and $I$ the identity tensor [^R0105].
- Scalar orientation measure used in the hybrid closure: $f_a = \tfrac{3}{2} a:a^T - \tfrac{1}{2}$, relating to the degree of alignment of $a$ [^R0105].

# Related concepts

- [plastic spin](/hardening_microstructure/plastic-spin.md)
- [closure approximation](/hardening_microstructure/closure-approximation.md)
- [texture](/hardening_microstructure/texture.md)
- [orientation distribution function](/hardening_microstructure/orientation-distribution-function.md)
- [coaxiality term](/plasticity/coaxiality-term.md)

[^R0105]: Development, Implementation, and Assessment of a Continuum Model of Anisotropic Behavior of Polycrystalline Materials Due to Texture using a Second Order Structure Tensor (2022), p. 1, 7, 8, 15, 19, 27, 29
