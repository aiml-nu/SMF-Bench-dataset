---
type: Model
title: hill 1948 yield criterion
description: Hill 1948 is a quadratic anisotropic yield criterion for sheet metals, with constants F, G, H, L, M, N (or F, G, H, N in plane stress) fitted from yield stresses and Lankford/strain-ratio data.
tags:
- yield criterion
- anisotropy
- hill 1948
- sheet metal
- plasticity
- lankford coefficients
aliases:
- Hill 1948 yield criterion
sources:
- id: R0017
  resource: /references/R0017.md
  title: Microstructural Modelling of Dual-Phase Steels through Polycrystalline Plasticity at RVE Level
- id: R0030
  resource: /references/R0030.md
  title: Comments on Anisotropic Yield Criteria
- id: R0033
  resource: /references/R0033.md
  title: 'Frequently used Anisotropic Yield Criteria for Sheet Metal Applications: A Review'
- id: R0288
  resource: /references/R0288.md
  title: Investigation of advanced strain-path dependent material models for sheet metal forming simulations
- id: R0290
  resource: /references/R0290.md
  title: Effect of continuous and discontinuous non-proportional loadings on formability of DX54 sheet material
- id: R0324
  resource: /references/R0324.md
  title: Stress Update Algorithm for Non-Associated Flow Metal Plasticity
- id: R0337
  resource: /references/R0337.md
  title: 'Investigation and comparative analysis of plastic instability criteria: Application to forming limit diagrams'
- id: R0389
  resource: /references/R0389.md
  title: Analysis of Wrinkling in Deep Drawing Processes
- id: R0407
  resource: /references/R0407.md
  title: Multiscale Modelling in Sheet Metal Forming (ed. D. Banabic)
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Hill 1948 is a quadratic anisotropic yield criterion used for sheet metal forming and forming limit studies. It is the first anisotropic yield criterion of this type and generalises von Mises through anisotropy constants. Its constants are identified from uniaxial yield stresses and strain ratios (r-values) in the rolling, diagonal and transverse directions, together with an equibiaxial yield stress.[^R0017][^R0033][^R0324][^R0337]

# Key facts

### Form and parameters
- Quadratic anisotropic yield function with parameters F, G, H, L, M, N describing the initial anisotropy of the sheet.[^R0033][^R0389][^R0407]
- Under plane stress it reduces to a form using G, H, F and N; the shear terms are present only through N.[^R0407][^R0030]
- Hill 1948 is the only one of the discussed criteria that includes shear-stress terms.[^R0030]
- Equivalent stress can be written with the orthotropic anisotropy matrix M built from Lankford coefficients r0, r45 and r90 in the orthotropic frame; M reduces to the von Mises criterion for a particular value of M.[^R0337]
- Hill 1948 is a special case of the BBC 2005 criterion with exponent k = 1 and normal anisotropy.[^R0407]

### Plane stress behaviour
- Under plane stress with rolling-direction axes at 0 and 90 degrees, the yield locus is a family of ellipses determined by r0 and r90.[^R0033][^R0030]
- Uniaxial yield stress at angle theta to the rolling direction is the rolling-direction yield stress divided by a function of theta, and the r-value follows from the same function.[^R0407]
- The criterion gives a reasonable approximation to the variation of R value with orientation angle.[^R0030]
- The criterion is said to overestimate the variation of yield strength with direction, according to one author.[^R0030]

### Identification and parameter values
- Parameters are calculated from yield stresses in the rolling, diagonal and transverse directions and the equibiaxial stress.[^R0324]
- For DC06 the equibiaxial yield stress was taken as 1.045 times the rolling-direction yield stress, following Butuc et al.[^R0324]
- Reported values: mild steel 0.68 mm thick had F 0.234, G 0.339, H 0.662, N 1.35; dual phase steel 1.2 mm thick had F 0.428, G 0.562, H 0.438, N 1.09.[^R0288]

### Accuracy and limitations
- Hill 1948 is simple, user-friendly and requires only four mechanical parameters, but in one review its yield loci and predictions showed poor agreement with experiments for AA3103 aluminium.[^R0033]
- Hill 1948 is considered adequate for steels where non-quadratic surfaces are not needed.[^R0288]
- The choice of yield function is a key factor for accurate springback prediction when anisotropic non-quadratic yield surfaces are required.[^R0288]
- It does not account for the Bauschinger effect or the effect of hydrostatic pressure on yielding.[^R0389][^R0017]

### Applications
- In a cup drawing study, Hill'48 with isotropic hardening predicted flange wrinkle heights and blank holding forces close to CPB06ex2 for square cups.[^R0389]
- For cylindrical cup drawing it predicted no wrinkles in the rolling-direction region, attributed to high anisotropy of the material.[^R0389]
- Macro-DIC strains for DX54 under non-proportional loading were translated into stress space using the Hill 1948 model.[^R0290]
- Hill 1948 is used with the hardening models to describe initial plastic anisotropy.[^R0017]

# Equations
- Equivalent stress: $\sigma_{Hill}=\sqrt{F(\sigma_y-\sigma_z)^2+G(\sigma_z-\sigma_x)^2+H(\sigma_x-\sigma_y)^2+2L\tau_{yz}^2+2M\tau_{zx}^2+2N\tau_{xy}^2}$, where F to N are anisotropy parameters.[^R0017]
- Plane stress yield function: $F(\sigma_y-\sigma_z)^2+G(\sigma_z-\sigma_x)^2+H(\sigma_x-\sigma_y)^2+2N\tau_{xy}^2=\bar{\sigma}^2$, with flow stress $\bar{\sigma}$.[^R0030]
- Plane stress form in principal stresses: $\sigma_1^2-\frac{2r_0}{1+r_0}\sigma_1\sigma_2+\frac{r_0(1+r_{90})}{r_{90}(1+r_0)}\sigma_2^2=\sigma_0^2$, where $\sigma_0$ is the rolling-direction yield stress and $r_0$, $r_{90}$ are the r-values at 0 and 90 degrees.[^R0033]
- Uniaxial strain ratio at angle $\theta$: $r_\theta=\frac{G\cos^4\theta+F\sin^4\theta+H\cos^2 2\theta+\frac12 N\sin^2 2\theta}{G\cos^2\theta+F\sin^2\theta}-1$, with $\theta$ the angle to the rolling direction.[^R0033]
- Equivalent stress: $\bar{\sigma}=\sqrt{\sigma':M:\sigma'}$, where $\sigma'$ is the deviatoric stress and $M$ the orthotropic anisotropy matrix.[^R0337]
- Effective-stress form: $\bar{\sigma}=\sqrt{\mathbf{T}:\mathbf{M}:\mathbf{T}}$, where $\mathbf{T}$ is the effective stress (deviatoric stress minus back-stress) and $\mathbf{M}$ the fourth-order anisotropy tensor.[^R0288]
- Yield function with isotropic hardening: $F = f_y - \sigma_{iso} = (\sigma_{11}^2 + \lambda_y \sigma_{22}^2 - 2\nu_y \sigma_{11}\sigma_{22} + \rho_y \sigma_{12}^2)^{1/2} - \sigma_{iso}$, where $\sigma_{iso}$ is the isotropic hardening stress.[^R0324]
- Parameters: $\lambda_y=(\sigma_0/\sigma_{90})^2$, $\nu_y=1+(\sigma_0/\sigma_{90})^2-(\sigma_0/\sigma_b)^2$, $\rho_y=2(\sigma_0/\sigma_{45})^2-0.5(\sigma_0/\sigma_b)^2$, with $\sigma_0$, $\sigma_{45}$, $\sigma_{90}$ the uniaxial yield stresses at RD, DD and TD and $\sigma_b$ the equibiaxial yield stress.[^R0324]
- Orthotropic form: $2f(\sigma_{ij})=F(\sigma_{22}-\sigma_{33})^2+G(\sigma_{33}-\sigma_{11})^2+H(\sigma_{11}-\sigma_{22})^2+2L\sigma_{23}^2+2M\sigma_{31}^2+2N\sigma_{12}^2=1$, with stresses along the orthotropic axes.[^R0407][^R0389]

# Practical guidance
- The choice of yield function is a key factor for accurate springback prediction when anisotropic non-quadratic surfaces are required; Hill 1948 may be inadequate in that case.[^R0288]
- For steels where non-quadratic surfaces are not needed, Hill'48 with six anisotropy coefficients is considered adequate.[^R0288]

# Related concepts

- [yield criterion](/plasticity/yield-criterion.md)
- [lankford coefficient](/plasticity/lankford-coefficient.md)
- [springback](/springback_residual/springback.md)
- [anisotropy](/plasticity/anisotropy.md)
- [von mises yield criterion](/plasticity/von-mises-yield-criterion.md)
- [plastic anisotropy](/plasticity/plastic-anisotropy.md)
- [J2 plasticity](/plasticity/j2-plasticity.md)
- [forming limit diagram](/formability_failure/forming-limit-diagram.md)
- [anisotropic yield criterion](/plasticity/anisotropic-yield-criterion.md)
- [strain ratio](/plasticity/strain-ratio.md)
- [yield strength variation with direction](/plasticity/yield-strength-variation-with-direction.md)
- [anisotropy coefficient](/plasticity/anisotropy-coefficient.md)

[^R0017]: Microstructural Modelling of Dual-Phase Steels through Polycrystalline Plasticity at RVE Level (2019), p. 13
[^R0030]: Comments on Anisotropic Yield Criteria (1985), p. 1, 5
[^R0033]: Frequently used Anisotropic Yield Criteria for Sheet Metal Applications: A Review (2016), p. 2, 4, 6
[^R0288]: Investigation of advanced strain-path dependent material models for sheet metal forming simulations (2007), p. 7, 15, 40
[^R0290]: Effect of continuous and discontinuous non-proportional loadings on formability of DX54 sheet material (2024), p. 14
[^R0324]: Stress Update Algorithm for Non-Associated Flow Metal Plasticity (2012), p. 2
[^R0337]: Investigation and comparative analysis of plastic instability criteria: Application to forming limit diagrams (2014), p. 4
[^R0389]: Analysis of Wrinkling in Deep Drawing Processes (2019), p. 21, 22, 69, 71, 99
[^R0407]: Multiscale Modelling in Sheet Metal Forming (ed. D. Banabic) (2016), p. 6, 7, 23, 24
