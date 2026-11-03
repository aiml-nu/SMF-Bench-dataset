---
type: Model
title: hill 1948 yield function
description: Hill 1948 is a quadratic anisotropic yield criterion for sheet metal that uses Lankford (R-value) coefficients to represent rolling-induced anisotropy.
tags:
- yield criterion
- anisotropy
- hill 1948
- lankford coefficient
- sheet metal
- plane stress
aliases:
- Hill 1948 yield function
sources:
- id: R0057
  resource: /references/R0057.md
  title: Analysis of formability of advanced high strength steel sheets with phenomenologically based failure criteria with separate treatment of instability, shear and normal fracture
- id: R0412
  resource: /references/R0412.md
  title: Mechanics of Sheet Metal Forming (NPTEL course playlist, NOC)
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
The Hill 1948 yield function is a quadratic anisotropic yield criterion used for sheet metal. It assumes three mutually orthogonal planes of symmetry aligned with the rolling, transverse and thickness directions. Its anisotropy coefficients are defined from Lankford coefficients (r0, r45, r90) or from uniaxial yield strengths, and it reduces to the von Mises criterion when R equals 1 [^R0412][^R0057].

# Key facts

### Formulation and reduction
- The general form uses coefficients F, G, H, L, M, N with three orthogonal planes of symmetry [^R0412]
- Uniaxial yield strengths X, Y, Z give F, G, H through X^2 = 1/(G+H), Y^2 = 1/(H+F), Z^2 = 1/(F+G) [^R0412]
- For thin sheet in plane stress, the criterion needs only yield strengths in the x, y and thickness directions plus one shear yield stress [^R0412]
- Under plane stress with principal axes aligned with orthotropy, it takes the form sigma1^2 + sigma2^2 - (2R0/(1+R0)) sigma1 sigma2 = sigma0^2 and reduces to von Mises when R0 = R90 = 1 [^R0412]
- For normal anisotropy (R0 = R90 = R), sigma0 equals sigma90 and the equi-biaxial yield stress ratio is sqrt((1+R)/2) [^R0412]

### Comparison with von Mises
- Hill 1948 predicts a yield locus inside von Mises when R is less than 1 and outside when R is greater than 1 [^R0412]
- It cannot explain the anomalous behavior in which aluminum alloys with R less than 1 have yield loci outside von Mises [^R0412]

### Applicability
- Applicable to sheets showing only 2 or 4 ears in deep drawing [^R0412]
- Predicts yield strength variation with direction poorly, but describes r-value variation acceptably [^R0412]
- Recommended for steel, but should be avoided for aluminum alloys [^R0412]
- Used in a study to simulate rolling-direction effects on fracture risk through the Hill 1948 yield locus [^R0057]

# Equations
- General Hill 1948 criterion: $F(\sigma_y-\sigma_z)^2+G(\sigma_z-\sigma_x)^2+H(\sigma_x-\sigma_y)^2+2L\tau_{yz}^2+2M\tau_{zx}^2+2N\tau_{xy}^2=1$, where F, G, H, L, M, N are anisotropy constants [^R0412]
- Principal-stress form: $F(\sigma_2-\sigma_3)^2+G(\sigma_3-\sigma_1)^2+H(\sigma_1-\sigma_2)^2=1$, where F, G, H are anisotropy coefficients related to R-values [^R0412]
- Coefficient F from yield strengths: $2F=\frac{1}{Y^2}+\frac{1}{Z^2}-\frac{1}{X^2}$, where X, Y, Z are yield strengths along the rolling, transverse and thickness directions [^R0412]
- Equivalent stress form: $\sigma_{eq}^{Hill}=\sqrt{(a_x)(\sigma_x-\sigma_y)^2+\dots}$, with anisotropy coefficients a_x, a_y, a_z, a_xy; the source structure is partially garbled [^R0057]
- Lankford-based coefficients (reconstructed from garbled source, treat with caution): $a_x=\frac{r_0(1+r_{90})}{r_{90}(1+r_0)}$, $a_y=\frac{r_0}{r_{90}}$, $a_{xy}=\frac{(r_0+r_{90})(2r_{45}+1)}{2r_{90}(1+r_0)}$ [^R0057]
- Equi-biaxial yield stress for normal anisotropy: $\sigma_b/\sigma_y=\sqrt{(1+R)/2}$, where $\sigma_b$ is the equi-biaxial yield stress, $\sigma_y$ the uniaxial yield strength and R the normal anisotropy [^R0412]

# Practical guidance
- Use Hill 1948 for steel sheet, where it is recommended [^R0412]
- Avoid Hill 1948 for aluminum alloys, where its predictions are poor [^R0412]

# Related concepts

- [yield locus](/plasticity/yield-locus.md)
- [lankford coefficient](/plasticity/lankford-coefficient.md)
- [anisotropy](/plasticity/anisotropy.md)
- [plastic anisotropy](/plasticity/plastic-anisotropy.md)
- [associated flow rule](/plasticity/associated-flow-rule.md)
- [r-value](/plasticity/r-value.md)
- [von mises yield criterion](/plasticity/von-mises-yield-criterion.md)
- [anomalous behavior](/plasticity/anomalous-behavior.md)
- [earing](/quality_defects/earing.md)

[^R0057]: Analysis of formability of advanced high strength steel sheets with phenomenologically based failure criteria with separate treatment of instability, shear and normal fracture (2011), p. 6, 8
[^R0412]: Mechanics of Sheet Metal Forming (NPTEL course playlist, NOC) (2024), p. 279, 280, 281, 283, 285, 286, 291, 292
