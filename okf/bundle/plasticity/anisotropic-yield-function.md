---
type: Model
title: anisotropic yield function
description: Yield criteria that describe direction-dependent (anisotropic) yielding of rolled sheet metal, including Hill-48, Yld2000-2d, Cazacu-Barlat, Yld2004-18p and the Kim-Van KV'12 family.
tags:
- yield criterion
- anisotropy
- sheet metal
- r-value
- plasticity
- fe simulation
sources:
- id: R0047
  resource: /references/R0047.md
  title: Stress-Invariants-Based Anisotropic Yield Functions and Its Application to Sheet Metal Plasticity
- id: R0430
  resource: /references/R0430.md
  title: Review of warm forming of aluminum-magnesium alloys
- id: R0500
  resource: /references/R0500.md
  title: Prediction of six or eight ears in a drawn cup based on a new anisotropic yield function
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Anisotropic yield functions are analytical yield criteria that describe the direction-dependent yielding of rolled sheets. Quadratic forms such as von Mises and Hill-48 are second-order, while Yld2000-2d, Cazacu-Barlat and Yld2004-18p are non-quadratic. Barlat-type functions describe planar and full 3D anisotropy of aluminium sheet and are widely used in finite element simulation.[^R0047][^R0430]

# Key facts

### Model capability and limitations
- Anisotropic yield criteria are needed to describe the anisotropic yield behaviour of cold-rolled sheets.[^R0047]
- Yld2004-18p predicts anisotropic plastic behaviour accurately but requires many experiments to identify its anisotropy coefficients.[^R0047]
- Yld2004-18p cannot describe hexagonal close-packed materials accurately because of their strong strength-differential effect.[^R0500]
- Many earlier yield functions such as Yld96 and Yld2000-2d predict only four ears in cup drawing.[^R0500]
- Barlat and Lian (1989) developed a yield function for orthotropic sheets under plane stress that gives results similar to Taylor/Bishop and Hill models.[^R0430]
- Barlat models are commonly used to define aluminium alloy behaviour in finite element simulations.[^R0430]

### Kim-Van KV'12 family
- The proposed KV'12 function uses two parameters, alpha and beta, and reduces to the von Mises function when both are zero.[^R0047]
- The symmetric form KV'12S has only even terms in stress, so it captures no tension-compression asymmetry; it is suited to BCC and FCC metals.[^R0047]
- The asymmetric form KV'12A has an odd third-invariant term that captures the strength differential effect; it is suited to HCP metals such as titanium and magnesium.[^R0047]

### Yld2004-18p specifics
- Yld2004-18p uses two linear transformations with 18 coefficients and an exponent.[^R0500]
- It is isotropic and convex and reduces to Hershey's isotropic yield function when all 18 coefficients equal unity.[^R0500]
- The recommended exponent is a = 8 for FCC and a = 6 for BCC materials.[^R0500]
- Identification requires tensile yield stresses and r-values at every 15 degrees from the rolling direction plus balanced biaxial data; 14 in-plane and 4 out-of-plane parameters are fitted by nonlinear minimization.[^R0500]

### Parameter fitting
- Parameter fitting minimises an error function built from normalised uniaxial yield stresses, Lankford R-values, equi-biaxial yield stress and Lankford modulus, using user-chosen weight factors.[^R0047]

# Equations
- KV'12 general form: $f \equiv J_2'^{6} + \alpha J_3'^{4} + \sum_{j=1}^{2}\beta_j\left(J_2'^{(6-\frac{3}{2}j)}\times J_3'^{j}\right)=k^{12}$, where $\alpha$ and $\beta_j$ are material parameters, $J_2'$ and $J_3'$ are the anisotropic second and third deviatoric stress invariants, and $k$ is the pure shear yield stress.[^R0047]
- KV'12S (symmetric): $f(J_2',J_3') \equiv (J_2')^{6}+\alpha (J_3')^{4}+\beta (J_2')^{3}(J_3')^{2}=k^{12}$.[^R0047]
- KV'12A (asymmetric): $f(J_2',J_3') \equiv (J_2')^{6}+\alpha (J_3')^{4}+\beta (J_2')^{9/2} J_3'=k^{12}$.[^R0047]
- Yld2004-18p effective stress: $\phi(\tilde S', \tilde S'') = \sum_{k}\sum_{l} |\tilde S'_k - \tilde S''_l|^{a} = 4\sigma_y^{a}$, where $\tilde S'$ and $\tilde S''$ are the two transformed deviators, $\tilde S'_k$ and $\tilde S''_l$ their principal values, $a$ the exponent, and $\sigma_y$ the flow stress.[^R0500]

# Practical guidance
- Use KV'12S for BCC and FCC metals and KV'12A for HCP metals such as titanium and magnesium.[^R0047]
- Use exponent a = 8 for FCC and a = 6 for BCC materials when fitting Yld2004-18p.[^R0500]
- Expect many experiments to be needed to identify Yld2004-18p coefficients.[^R0047]

# Related concepts

- [finite element simulation](/process_design_simulation/finite-element-simulation.md)
- [stress invariants](/plasticity/stress-invariants.md)
- [strength differential effect](/plasticity/strength-differential-effect.md)
- [lankford coefficient](/plasticity/lankford-coefficient.md)
- [convexity condition](/plasticity/convexity-condition.md)
- [von mises yield criterion](/plasticity/von-mises-yield-criterion.md)
- [yield locus](/plasticity/yield-locus.md)
- [r-value](/plasticity/r-value.md)
- [earing](/quality_defects/earing.md)
- [yield surface](/plasticity/yield-surface.md)

[^R0047]: Stress-Invariants-Based Anisotropic Yield Functions and Its Application to Sheet Metal Plasticity (2023), p. 2, 3, 4, 5, 9, 15
[^R0430]: Review of warm forming of aluminum-magnesium alloys (2008), p. 7
[^R0500]: Prediction of six or eight ears in a drawn cup based on a new anisotropic yield function (2006), p. 2, 4, 5
