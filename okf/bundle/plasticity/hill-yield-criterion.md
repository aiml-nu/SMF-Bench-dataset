---
type: Model
title: hill yield criterion
description: 'Hill yield criterion: a quadratic (and later generalised) anisotropic yield function for sheet metal, parameterised by Lankford r-values from tensile tests.'
tags:
- yield criterion
- hill
- anisotropy
- lankford r-value
- sheet metal
- plasticity
sources:
- id: R0032
  resource: /references/R0032.md
  title: Yield criteria for anisotropic elasto-plastic metals
- id: R0058
  resource: /references/R0058.md
  title: Numerical analysis of failure in sheet metal forming with experimental validation
- id: R0099
  resource: /references/R0099.md
  title: Yield Surface Identification of Functional Materials and Its Evolution Reflecting Deformation History under Complex Loadings (project description)
- id: R0106
  resource: /references/R0106.md
  title: A Method for Direct Measurement of Multiaxial Stress-Strain Curves in Sheet Metal
- id: R0296
  resource: /references/R0296.md
  title: Investigation of a stress based failure criterion for sheet metal
- id: R0321
  resource: /references/R0321.md
  title: Introduction to Sheet Metal Forming Processes
- id: R0407
  resource: /references/R0407.md
  title: Multiscale Modelling in Sheet Metal Forming (ed. D. Banabic)
- id: R0555
  resource: /references/R0555.md
  title: 'Chapter 1: mathematical background - in Metal Forming Analysis (R.H. Wagoner, J.-L. Chenot)'
- id: R0578
  resource: /references/R0578.md
  title: 'Chapter 11: sheetforming analysis - in Metal Forming Analysis (R.H. Wagoner, J.-L. Chenot)'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
The Hill yield criterion is a quadratic anisotropic yield function used for sheet metal and for general stress states in finite element codes. Its parameters are obtained from Lankford (plastic strain ratio) coefficients measured at 0, 45 and 90 degrees to the rolling direction. It reduces to the von Mises criterion when the r-values are unity. Its accuracy is limited for rounded-off aluminium yield surfaces, and modified exponent forms have been used to improve fit.

# Key facts

### Formulation and parameters
- Hill's quadratic function gives simple orthotropic anisotropy suitable for rolled sheet metal, expressed through r-values [^R0555]
- The Hill criterion is an orthotropic model with symmetry planes aligned with the rolling direction, and is the most common sheet anisotropy model [^R0321][^R0032]
- Hill's material coefficients are determined from Lankford coefficients measured at 0, 45 and 90 degrees to the rolling direction [^R0058]
- Effective stress from Hill's criterion depends on the stress ratio and r0 and r90 [^R0296]
- Yld91 with m=2 and symmetric C' reduces to Hill48 [^R0407]
- The HMH (Huber-Mises-Hencky) yield criterion is the isotropic basis of the stress ellipsoid representation of yielding [^R0099]

### Reduction to von Mises
- Hill's quadratic function reduces to the von Mises function when all r-values equal unity [^R0555]
- When f=g=h=1/2 and n=3/2 the Hill function reduces to the von Mises isotropic yield function [^R0058]

### Strengths and limitations
- The Hill criterion is the most widely used criterion for general stress states because its parameters are easily determined from standard tensile tests [^R0032]
- The Hill quadratic criterion cannot accurately describe the rounded-off Tresca-like yield surface observed for aluminium [^R0032]
- Quadratic criteria cannot describe the anomalous angular dependence of yield stress and Lankford coefficient of FCC and BCC polycrystals [^R0032]
- The 1979 Hill criterion with an experimental M of 2.5 gave more accurate strain distributions than the 1948 criterion for IF steel in the OSU formability test [^R0578]
- The 1948 criterion overpredicted minor strain, and the friction coefficient could only partly compensate for the major strain error [^R0578]
- Best-fit friction coefficient depends on yield surface shape, so the friction coefficient used in forming analysis can mask constitutive and element errors [^R0578]

### Modified exponent form
- A modified Hill criterion with exponent m and plastic strain ratio r gives biaxial multiplication factors for stress and strain; the original Hill criterion fixed m = 2, while soft commercial aluminium has m about 1.7 to 1.8 [^R0106]
- For AA5182 the weighted average plastic strain ratio was 0.887, and with m = 1.75 the modified Hill factors were fr = 0.967 and fe = 0.468 [^R0106]

### Applications and calibration
- The model for Al 2008-T4 used Hill's criterion with r0=0.58, r45=0.85 and r90=0.78 [^R0296]
- In Gurson-type modelling of a porous matrix obeying Hill plasticity, the same dissipation-based approach gives a Gurson-type model, but the parameters must be recalibrated and depend on the mechanical parameters of Hill's criterion [^R0407]

# Equations
- Hill quadratic yield function: $F(\sigma_y-\sigma_z)^2+G(\sigma_z-\sigma_x)^2+H(\sigma_x-\sigma_y)^2+2L\tau_{yz}^2+2M\tau_{zx}^2+2N\tau_{xy}^2=1$, where $F,G,H,L,M,N$ are anisotropy parameters derived from strengths and $\sigma$, $\tau$ are stress components [^R0032]
- Plastic anisotropy ratio: $r=\varepsilon_w/\varepsilon_t$, where $\varepsilon_w$ is width plastic strain and $\varepsilon_t$ is thickness plastic strain in a sheet tensile test [^R0555]
- Average plastic anisotropy ratio: $\bar r=\frac{r_0+2r_{45}+r_{90}}{4}$, from tests at 0, 45 and 90 degrees to the rolling direction [^R0555][^R0058]
- Modified Hill biaxial factor: the source gives $f_r$ in a partly garbled printed form involving $r$ and the Hill exponent $m$; the tabulated factors are the reliable values [^R0106]

# Practical guidance
- Calibrate Hill parameters from Lankford coefficients at 0, 45 and 90 degrees to the rolling direction [^R0058]
- When a Gurson-type model uses Hill plasticity, recalibrate its parameters rather than reusing values from the von Mises case [^R0407]
- Do not treat a best-fit friction coefficient as a physical property, since it can compensate for yield surface and element errors [^R0578]

# Related concepts

- [von mises yield criterion](/plasticity/von-mises-yield-criterion.md)
- [lankford coefficient](/plasticity/lankford-coefficient.md)
- [yield surface](/plasticity/yield-surface.md)
- [gurson model](/formability_failure/gurson-model.md)
- [plastic anisotropy](/plasticity/plastic-anisotropy.md)
- [plastic strain ratio](/plasticity/anisotropy-coefficient-r.md)
- [yield locus](/plasticity/yield-locus.md)
- [anisotropy coefficient](/plasticity/anisotropy-coefficient.md)
- [effective stress](/plasticity/effective-stress.md)
- [anisotropy](/plasticity/anisotropy.md)
- [lankford ratio](/plasticity/lankford-ratio.md)
- [yld91 yield criterion](/plasticity/yld91-yield-criterion.md)

[^R0032]: Yield criteria for anisotropic elasto-plastic metals (1995), p. 9, 18, 22
[^R0058]: Numerical analysis of failure in sheet metal forming with experimental validation (2001), p. 5
[^R0099]: Yield Surface Identification of Functional Materials and Its Evolution Reflecting Deformation History under Complex Loadings (project description) (2020), p. 1
[^R0106]: A Method for Direct Measurement of Multiaxial Stress-Strain Curves in Sheet Metal (2007), p. 6, 7
[^R0296]: Investigation of a stress based failure criterion for sheet metal (2008), p. 6, 12
[^R0321]: Introduction to Sheet Metal Forming Processes (2001), p. 26
[^R0407]: Multiscale Modelling in Sheet Metal Forming (ed. D. Banabic) (2016), p. 167, 169
[^R0555]: Chapter 1: mathematical background - in Metal Forming Analysis (R.H. Wagoner, J.-L. Chenot) (2001), p. 11, 12
[^R0578]: Chapter 11: sheetforming analysis - in Metal Forming Analysis (R.H. Wagoner, J.-L. Chenot) (2001), p. 41, 42, 46
