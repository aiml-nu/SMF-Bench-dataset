---
type: Model
title: hill48 yield criterion
description: Hill48 is a quadratic anisotropic yield criterion extending von Mises to orthotropic sheet, with coefficients identified either from R-values (Hill48-r) or yield stresses (Hill48-s).
tags:
- hill48
- yield criterion
- anisotropy
- sheet metal
- lankford
- orthotropic
aliases:
- Hill48 yield criterion
sources:
- id: R0048
  resource: /references/R0048.md
  title: A non-associated constitutive model based on yld2004-18p yield criterion and its applications on sheet metal forming analysis
- id: R0055
  resource: /references/R0055.md
  title: Advanced Failure Prediction Methods in Sheet Metal Forming - 5th Forming Technology Forum Zurich 2012 Proceedings
- id: R0404
  resource: /references/R0404.md
  title: Experimental and numerical study of process limits for deep drawing of dome-structured sheet metals (C.G. Dengiz, K. Yildizli)
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Hill48 is a quadratic anisotropic yield criterion that extends von Mises to orthotropic rolled sheet and is widely used in sheet metal forming because of its convenience [^R0048]. Its coefficients F, G, H, L, M, N can be identified from directional R-values (Hill48-r, capturing deformation anisotropy) or from directional yield stresses (Hill48-s, capturing stress anisotropy) [^R0048]. The parameters are identified from data on the orthogonal axes only [^R0048].

# Key facts

### Identification
- Hill48-r captures deformation anisotropy and Hill48-s captures stress anisotropy [^R0048].
- Under a non-associated flow rule, the yield function is identified from directional yield stresses and the plastic potential from directional R-values, since their anisotropic parameters are independent [^R0048].
- Under plane stress, parameters were computed from yield ratios R22, R33, R12 using R0, R45, R90 [^R0404].

### Reported values
- DP980 Hill48-s: H=0.4559, F=0.4845, G=0.5441, L=M=N=1.5201 [^R0048].
- DP980 Hill48-r: H=0.4086, F=0.4261, G=0.5914, L=M=N=1.5771 [^R0048].
- 2205 DSS: F=0.558, G=0.390, H=0.609, N=2.536 [^R0404].
- DC04 sheet: anisotropy coefficients determined at 0 and 90 degrees to the rolling direction [^R0055].

### Performance limitations
- With an associated flow rule, Hill48 cannot reproduce the small ear near 0 degrees in AA2090-T3 cup drawing, whereas the non-associated Hill48 reproduced it [^R0048].
- In DP980 hole expansion, all associated Hill48 models predicted circumferential thinning peaks and troughs in positions opposite to experiment [^R0048].

# Equations
- Hill48 equivalent stress (paper convention): $f=\sqrt{H(\sigma_{xx}-\sigma_{yy})^2+F(\sigma_{yy}-\sigma_{zz})^2+G(\sigma_{zz}-\sigma_{xx})^2+2L\sigma_{yz}^2+2M\sigma_{zx}^2+2N\sigma_{xy}^2}$, where $\sigma_{ij}$ are stress components and $F,G,H,L,M,N$ are anisotropy coefficients [^R0048][^R0404].
- Hill48-r identification: $F=\frac{r_0}{r_{90}(1+r_0)}$, $G=\frac{1}{1+r_0}$, $H=\frac{r_0}{1+r_0}$, $L=M=N=\frac{(r_0+r_{90})(1+2r_{45})}{2r_{90}(1+r_0)}$, where $r_0,r_{45},r_{90}$ are directional R-values [^R0048].
- Hill48-s identification: $2F=\frac{\sigma_0^2}{\sigma_{90}^2}+\frac{\sigma_0^2}{\sigma_{EB}^2}-1$, $2G=\frac{\sigma_0^2}{\sigma_{EB}^2}+1-\frac{\sigma_0^2}{\sigma_{90}^2}$, $2H=1+\frac{\sigma_0^2}{\sigma_{90}^2}-\frac{\sigma_0^2}{\sigma_{EB}^2}$, $2L=2M=2N=\frac{4\sigma_0^2}{\sigma_{45}^2}-\frac{\sigma_0^2}{\sigma_{EB}^2}$, where $\sigma_0,\sigma_{45},\sigma_{90}$ are directional yield stresses and $\sigma_{EB}$ is the equibiaxial yield stress [^R0048]. The source writes the constant terms as $\sigma_0^2/\sigma_0^2$, which equals 1.
- Yield-ratio form: $F=\frac{1}{2}\left(\frac{1}{R_{22}^2}+\frac{1}{R_{33}^2}-\frac{1}{R_{11}^2}\right)$, $G=\frac{1}{2}\left(\frac{1}{R_{11}^2}+\frac{1}{R_{33}^2}-\frac{1}{R_{22}^2}\right)$, $H=\frac{1}{2}\left(\frac{1}{R_{11}^2}+\frac{1}{R_{22}^2}-\frac{1}{R_{33}^2}\right)$, $N=\frac{3}{2R_{12}^2}$, where $R_{ij}$ are yield stress ratios [^R0404].

# Practical guidance
- Under a non-associated flow rule, identify the yield function from directional yield stresses and the plastic potential from directional R-values [^R0048].
- With an associated flow rule, expect deficiencies in ear prediction and hole-expansion thinning patterns, as observed in the cited studies [^R0048][^R0048].

# Related concepts

- [anisotropy](/plasticity/anisotropy.md)
- [r-value](/plasticity/r-value.md)
- [non-associated flow rule](/plasticity/non-associated-flow-rule.md)
- [yield locus](/plasticity/yield-locus.md)
- [plastic potential](/plasticity/plastic-potential.md)
- [yield function](/plasticity/yield-function.md)
- [yld2004-18p yield criterion](/plasticity/yld2004-18p-yield-criterion.md)
- [forming limit band](/formability_failure/forming-limit-band.md)
- [delta method](/process_design_simulation/delta-method.md)
- [swift hardening law](/hardening_microstructure/swift-hardening-law.md)
- [lankford coefficient](/plasticity/lankford-coefficient.md)
- [plane stress](/plasticity/plane-stress.md)

[^R0048]: A non-associated constitutive model based on yld2004-18p yield criterion and its applications on sheet metal forming analysis (2025), p. 1, 2, 8, 12, 17, 18
[^R0055]: Advanced Failure Prediction Methods in Sheet Metal Forming - 5th Forming Technology Forum Zurich 2012 Proceedings (2012), p. 136
[^R0404]: Experimental and numerical study of process limits for deep drawing of dome-structured sheet metals (C.G. Dengiz, K. Yildizli) (2017), p. 5, 6, 7
