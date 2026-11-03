---
type: Model
title: anisotropic yield criterion
description: Mathematical yield functions that describe how the yield stress of anisotropic sheet and bar metals depends on stress state and loading direction, kept simple enough to calibrate mainly from uniaxial tension tests.
tags:
- yield criterion
- anisotropy
- sheet metal
- plane stress
- barlat
- hosford
sources:
- id: R0030
  resource: /references/R0030.md
  title: Comments on Anisotropic Yield Criteria
- id: R0035
  resource: /references/R0035.md
  title: An anisotropic yield criterion for sheet metals
- id: R0040
  resource: /references/R0040.md
  title: 'Parameter Estimation and Application of Anisotropic Yield Criteria for Cylindrical Aluminum Extrusions: Theoretical Developments and Stereo DIC Measurements'
- id: R0100
  resource: /references/R0100.md
  title: Yield Surface Identification of Functional Materials and Its Evolution Reflecting Deformation History under Complex Loadings
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Anisotropic yield criteria are mathematical yield functions describing direction-dependent yielding of sheet and bar materials. They extend the classical von Mises criterion, which must be modified to account for plastic anisotropy when simulating sheet forming. An anisotropic criterion must describe material behaviour reasonably well yet have parameters that are easily evaluated, preferably from uniaxial tension tests [^R0035][^R0030].

# Key facts

### Motivation and scope
- The von Mises classical yield criterion must be modified to account for plastic anisotropy of sheet metals when simulating sheet forming [^R0035].
- An anisotropic yield criterion must be assumed for analyses of sheet metal forming [^R0030].
- Out-of-plane shear terms are neglected in the yield criteria considered, since the arguments address loading of sheet metals [^R0030].

### Criterion families
- Implicit orthotropic plane-stress yield functions extend von Mises by including anisotropy coefficients [^R0035].
- A proposed criterion is derived from the Barlat and Lian (1989) orthotropic plane-stress yield function and adds two extra coefficients b and c to better represent sheet plastic behaviour [^R0035].
- The proposed criterion uses seven coefficients (a, b, c, d, e, f, g) plus the exponent k, giving more flexibility than the earlier form [^R0035].
- Convexity of the yield surface is ensured when a lies in the interval 0 to 1 and k is a strictly positive integer [^R0035].
- The Barlat Yld91 criterion uses six material parameters (a, b, c, f, g, h) obtained from uniaxial tension and shear tests in orthotropic directions [^R0040].
- For an isotropic material all Barlat parameters equal one; deviations from unity indicate anisotropy, and the criterion reduces to von Mises when m equals 2 with all parameters one [^R0040].
- For FCC aluminum the Barlat exponent is m = 8 [^R0040].
- A fully anisotropic von Mises-type quadratic yield form has 21 independent components in its symmetric 6x6 coefficient matrix [^R0100].
- The Barlat YLD2000-2d criterion is widely used for sheet metal forming and uses linear transformations of the stress tensor to fit anisotropic yield surfaces [^R0100].
- Hosford's 1980 anisotropic criterion is a special case of the generalized Hill criterion for planar anisotropy; it captures differences between rolling, transverse and diagonal yield strengths and gives more realistic predictions in deep drawing [^R0100].

### Application to bars
- For extruded Al6061-T6 round bars, isotropic von Mises models underestimated or overestimated shear strains for the two extrusions, while the Yld91 anisotropic model agreed with experiments within about 5 percent [^R0040].
- Yld91 was chosen over higher-parameter models because the small 28.575 mm bar diameter limited specimen extraction and the extrusion gave similar response in all circumferential directions [^R0040].

# Equations
- Equivalent stress of the anisotropic criterion: $\bar{\sigma}=\left[a(b\Gamma+c\Psi)^{2k}+a(b\Gamma-c\Psi)^{2k}+(1-a)(2c\Psi)^{2k}\right]^{1/2k}$, where $\Gamma$ and $\Psi$ are linear and quadratic stress functions and $a$, $b$, $c$, $k$ are material parameters [^R0035].
- Implicit yield surface: $\Phi(\bar{\sigma},Y)=\bar{\sigma}-Y=0$, where $Y$ is the yield parameter (flow stress reference) and $\bar{\sigma}$ the equivalent stress [^R0035].
- Barlat effective stress: $\sigma = \sigma_{Ba} = \left(\tfrac{1}{2}\right)^{1/m}(3J_2)^{1/2}\left(\ldots\right)^{1/m}$, where $m$ is an integer exponent, $J_2$ and $J_3$ are the second and third deviatoric stress invariants, and the bracketed term contains the anisotropy parameters a, b, c, f, g, h [^R0040].
- Anisotropic von Mises quadratic yield condition in Voigt notation: $\sigma^T K \sigma=1$, where $\sigma$ is the stress vector and $K$ the symmetric yield-parameter matrix [^R0100][^R0030].

# Related concepts

- [plastic anisotropy](/plasticity/plastic-anisotropy.md)
- [von mises yield criterion](/plasticity/von-mises-yield-criterion.md)
- [hill 1948 yield criterion](/plasticity/hill-1948-yield-criterion.md)
- [hill 1979 yield criterion](/plasticity/hill-1979-yield-criterion.md)
- [strain ratio](/plasticity/strain-ratio.md)
- [yield locus](/plasticity/yield-locus.md)
- [r-value](/plasticity/r-value.md)
- [equi-biaxial tensile test](/testing_characterisation/equi-biaxial-tensile-test.md)
- [effective stress](/plasticity/effective-stress.md)
- [incremental plasticity](/plasticity/incremental-plasticity.md)
- [hill criterion](/plasticity/hill-criterion.md)
- [bauschinger effect](/hardening_microstructure/bauschinger-effect.md)

[^R0030]: Comments on Anisotropic Yield Criteria (1985), p. 1
[^R0035]: An anisotropic yield criterion for sheet metals (2004), p. 1, 2, 4
[^R0040]: Parameter Estimation and Application of Anisotropic Yield Criteria for Cylindrical Aluminum Extrusions: Theoretical Developments and Stereo DIC Measurements (2021), p. 1, 3, 4, 5, 12, 13
[^R0100]: Yield Surface Identification of Functional Materials and Its Evolution Reflecting Deformation History under Complex Loadings (2025), p. 100, 101, 104
