---
type: Model
title: yield locus
description: The yield locus is the curve (plane stress) or surface (3D) in principal stress space bounding elastic states, whose size, shape and position govern the onset of plastic flow and predicted forming limits.
tags:
- yield locus
- yield surface
- anisotropy
- yield criteria
- stress space
- forming limits
sources:
- id: R0033
  resource: /references/R0033.md
  title: 'Frequently used Anisotropic Yield Criteria for Sheet Metal Applications: A Review'
- id: R0035
  resource: /references/R0035.md
  title: An anisotropic yield criterion for sheet metals
- id: R0041
  resource: /references/R0041.md
  title: Recent Anisotropic Yield Criteria for Sheet Metals
- id: R0042
  resource: /references/R0042.md
  title: A New Yield Criterion for Orthotropic Sheet Metals under Plane-Stress Conditions
- id: R0055
  resource: /references/R0055.md
  title: Advanced Failure Prediction Methods in Sheet Metal Forming - 5th Forming Technology Forum Zurich 2012 Proceedings
- id: R0057
  resource: /references/R0057.md
  title: Analysis of formability of advanced high strength steel sheets with phenomenologically based failure criteria with separate treatment of instability, shear and normal fracture
- id: R0106
  resource: /references/R0106.md
  title: A Method for Direct Measurement of Multiaxial Stress-Strain Curves in Sheet Metal
- id: R0132
  resource: /references/R0132.md
  title: 'Mechanics of Sheet Metal Forming, Week 3 Lecture 6: Sheet Deformation in Plane Stress'
- id: R0278
  resource: /references/R0278.md
  title: Innovative experimental setup for the investigation of material models with regard to strain hardening behavior
- id: R0286
  resource: /references/R0286.md
  title: 'Differential Hardening in Sheet Metal Under Biaxial Loading: A Theoretical Framework'
- id: R0290
  resource: /references/R0290.md
  title: Effect of continuous and discontinuous non-proportional loadings on formability of DX54 sheet material
- id: R0318
  resource: /references/R0318.md
  title: Determination of flow stress for sheet metal forming using the viscous pressure bulge (VPB) test
- id: R0342
  resource: /references/R0342.md
  title: 'Damage in sheet metal forming: prediction of necking phenomenon'
- id: R0407
  resource: /references/R0407.md
  title: Multiscale Modelling in Sheet Metal Forming (ed. D. Banabic)
- id: R0412
  resource: /references/R0412.md
  title: Mechanics of Sheet Metal Forming (NPTEL course playlist, NOC)
- id: R0430
  resource: /references/R0430.md
  title: Review of warm forming of aluminum-magnesium alloys
- id: R0455
  resource: /references/R0455.md
  title: Friction and Lubrication in Sheet Metal Forming
- id: R0456
  resource: /references/R0456.md
  title: Drawbead Forces in Sheet Metal Forming
- id: R0567
  resource: /references/R0567.md
  title: Appendix A1 Yielding in three dimensional s - in Mechanics of Sheet Metal Forming, 2nd ed. (Z. Marciniak, J.L. Duncan, S.J. Hu)
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
The yield locus is the set of stress states at which plastic yielding begins, plotted in principal stress space; for plane stress sheet it is a curve in the sigma1-sigma2 plane, and in three principal stresses it is a yield surface with the hydrostatic line as its axis [^R0412]. It can be measured experimentally with biaxial tests or predicted from a yield criterion [^R0033]. Its shape reflects anisotropy and asymmetry and strongly affects predicted forming limits [^R0407][^R0055].

# Key facts

### Definition and geometry
- For plane stress the yield locus is the horizontal section of the von Mises cylinder or Tresca hexagon through the origin, with sigma_3 = 0 [^R0567].
- Yield loci are written in polar coordinates with the function normalised by the current yield stress in equibiaxial tension [^R0286].
- The family of loci is idealised as non-intersecting and singly infinite, parameterised by plastic work per unit volume [^R0286][^R0286].
- Loci are constructed to be convex; the admissible variation of m(theta) must be constrained to keep them convex, and outer loci can act as a cut-off reflecting saturation hardening [^R0286].
- Yield loci of textured fcc and bcc sheets lie between the von Mises and Tresca predictions, the differences being due to rolling texture [^R0407].
- Annealed brass was circular in the normal stress plane, consistent with Mises up to plastic strain 0.1 [^R0455][^R0456].
- Annealed low carbon steel was isotropic, close to Tresca at small strain and approaching Mises as strain increases [^R0455].
- Annealed aluminium has hexagonal yield loci (r = 0.61) rather than elliptical ones [^R0456].

### Evolution with strain
- Strain hardening expands the yield locus, since the flow stress increases with plastic deformation [^R0412].
- Assuming the shape stays the same, the locus expands in size with strain hardening [^R0412][^R0412].
- Size is defined by the magnitude of effective stress, while shape is set by the form of the yield function [^R0412].
- The shape, size and location of the yield locus change with strain level [^R0106].
- Under isotropic hardening the locus expands with plastic deformation [^R0286].
- Prestraining enlarges and distorts the yield loci; the subsequent yield stress is lowest opposite the prestrain direction due to the Bauschinger effect [^R0455][^R0456].
- Under Hill 1948, isotropic hardening and normality, the stress path is nearly normal to the locus in discontinuous loading but not in continuous loading; the rate of expansion sets the strain hardening rate [^R0290].
- The size of the yield locus for 5083-O decreased drastically with increasing temperature across 30-300 C at 10 1/s [^R0430].

### Stress paths and loading modes
- The proportional stress path is alpha = sigma2/sigma1, and yielding occurs where the path meets the locus [^R0412].
- Points for alpha = 1, 1/2, 0, -1 and -infinity correspond to equi-biaxial stretching, plane strain, uniaxial tension, drawing and uniaxial compression [^R0412][^R0132].
- Stress ratio alpha is derived from strain path beta using the Levy-Mises flow rule [^R0132].
- Under uniaxial tension flow stress is unaffected by r-value, whereas under biaxial bulging it changes considerably with r [^R0318].
- Anisotropy changes flow stress under biaxial but not uniaxial loading .

### Experimental determination
- The initial yield locus is built from elastic-to-plastic transition points measured along different proportional stress paths [^R0412].
- Yield loci can be obtained with cross tensile specimens or biaxial stretch-drawing on a CNC machine, or mathematically from a yield criterion [^R0033].
- Yield loci are costly and time-consuming to measure experimentally [^R0033].
- Biaxial cruciform tests are used to obtain the yield locus [^R0430].
- Mapping the locus requires detecting yield along a multiaxial strain path while measuring imposed stresses simultaneously [^R0106].
- The locus can be built from point-by-point virtual experiments sampling several stress ratios [^R0407][^R0407].
- Mechanically calibrated loci fitted mainly to uniaxial data may be inaccurate near biaxial stress states reached in cup drawing [^R0407].
- Yield stress against angle to rolling direction and r-value against angle are used as one-dimensional views of the locus [^R0042].
- Combining three specimen geometries and three rolling directions allows validation with few geometries [^R0278].

### Yield criteria and models
- Hill 48 is a quadratic criterion suitable for standard steel and orthotropic sheets, but it fails to describe the aluminium anomaly [^R0342].
- Banabic's orthotropic criterion uses eight parameters under plane stress, with k = 3 for FCC (steel) and k = 4 for BCC (aluminium), giving seven independent parameters [^R0342].
- Yld2000-2D uses eight parameters alpha1 to alpha8 plus exponent m and suits non-ferrous sheet [^R0055].
- For HCP magnesium AZ31B, the CBP05 function captures tension-compression asymmetry through k and anisotropy through a linear transformation tensor C [^R0055].
- Yield criteria such as Hill 1948 and Barlat 1989 are implemented in FORM-CERT and MATFORM to compute FLCs [^R0407].
- Phenomenological loci are generally limited to initial anisotropy, since evolution with deformation is hard to predict without microstructure modelling [^R0407].
- Crystal-plasticity interpolated loci may have non-smooth normals and be non-convex, causing convergence problems in normality-based stress integration [^R0407].
- Crystal plasticity virtual experiments predicted a maximum uniaxial yield stress near 45 degrees to RD, while mechanical testing gave a minimum; correct ears were predicted only by texture-based models [^R0407].
- Predicted loci for A6XXX-T4 and SPCE matched experimental loci well [^R0035][^R0042].
- Predicted and experimental loci for AA3103-0 agreed very well for three criteria; Barlat 2000-2d and Cazacu-Barlat predicted uniaxial yield stress distribution better than BBC2000 (about 3% deviation) [^R0041].
- The generic yield function uses equivalent stress and isotropic expansion q from the initial rolling-direction yield stress [^R0057].
- Yield locus parameters should be expressed as functions of plastic strain, since strain before rupture varies strongly with strain ratio [^R0055].
- For AZ31B at room temperature, asymmetric/anisotropic surfaces predict significant tension-compression asymmetry up to effective plastic strain about 0.15; a crystal-plasticity-fitted surface can give negative hardening slope at low strain [^R0055].

### Effects on formability
- Tresca, von Mises and anisotropic loci give different cup wall stresses for the same plane strain path, so the stress at which deformation starts depends on the criterion [^R0412].
- Using von Mises instead of Tresca gives a slightly larger limiting drawing ratio for the same material [^R0412].
- The locus shape influences limit strains predicted in FLC models [^R0407].
- Sharpness of the locus in the biaxial range determines formability under equi-biaxial stretching [^R0407].
- The quasi-stable straining stage is extremely sensitive to locus shape, including Bauschinger effect, non-isotropic hardening and normal anisotropy [^R0455][^R0456].
- Yield surface modelling is very important for necking evaluation [^R0342].
- Accurate yield loci are indispensable for accurate forming limit calculation, since fitted benchmark loci differ noticeably in predicted FLCs [^R0055].
- For a von Mises material under plane strain with through-thickness shear, the stress mode lies on a hyperplane in the 3D locus section [^R0407].

# Equations
- Effective stress for plane stress von Mises, with alpha = sigma2/sigma1: $\bar{\sigma}=\sqrt{\sigma_1^2-\sigma_1\sigma_2+\sigma_2^2}=\sqrt{1-\alpha+\alpha^2}\,\sigma_1$ where $\sigma_1,\sigma_2$ are principal in-plane stresses and $\alpha$ the stress ratio [^R0412][^R0132]. In equi-biaxial stretching (alpha = 1), sigma1 = sigma2 = sigma_bar [^R0412].
- Yield condition with isotropic hardening: $f = \sigma_{eq}(\sigma) - (\sigma_{10} + q) \le 0$, where $\sigma_{10}$ is the initial yield stress in the rolling direction and $q$ the isotropic expansion [^R0057].
- Yield function in polar coordinates: $\phi(\tau,\theta)=\sigma$, where $\tau$ is the radial stress, $\theta$ the polar angle and $\sigma$ the current equibiaxial yield stress [^R0286].
- Banabic yield stress: $\sigma=[a(bT+c\Psi)^{2k}+a(bT-c\Psi)^{2k}+(1-a)(2c\Psi)^{2k}]^{1/2k}$, with $a,b,c$ material constants and $k=3$ (FCC) or $4$ (BCC) [^R0342].
- Principal stresses on the locus: $\sigma_1=(M(q)-q\,dM/dq)\,s_0$ and $\sigma_2=-(dM/dq)\,s_0$, where $M(q)$ is the polycrystal Taylor factor, $q$ the principal strain ratio and $s_0$ a hardness parameter [^R0407].
- Extended yield function: $F(\sigma,z)=\bar{\sigma}(\sigma,z)-Y\le 0$, with $\sigma$ the Cauchy stress, $z$ the state variables, $Y$ the reference yield stress [^R0407].
- Cup wall stress under von Mises plane strain: $\sigma_\phi=\frac{2}{\sqrt{3}}Y$, where $Y$ is the yield stress; for Tresca the cup wall stress equals $Y$ [^R0412].
- Effective plastic strain: $\bar{\varepsilon}=\frac{\sqrt{2}}{3}\sqrt{(\varepsilon_x-\varepsilon_y)^2+(\varepsilon_y-\varepsilon_z)^2+(\varepsilon_z-\varepsilon_x)^2}$, with $\varepsilon_x,\varepsilon_y,\varepsilon_z$ principal strains [^R0456].

# Practical guidance
- Measure or fit yield loci at parameters expressed as functions of plastic strain rather than only at initial yielding, because predicted FLCs differ otherwise [^R0055].
- Use texture-based or virtual-experiment loci when near-biaxial states matter, since uniaxial-calibrated loci may be inaccurate there [^R0407].
- Use a criterion that distinguishes BCC from FCC behaviour when predicting necking over a range of materials [^R0342].
- Constrain loci to remain convex and use outer loci as a saturation cut-off [^R0286].

# Related concepts

- [von mises yield criterion](/plasticity/von-mises-yield-criterion.md)
- [forming limit curve](/formability_failure/forming-limit-curve.md)
- [strain hardening](/hardening_microstructure/strain-hardening.md)
- [yield criterion](/plasticity/yield-criterion.md)
- [plastic anisotropy](/plasticity/plastic-anisotropy.md)
- [anisotropy](/plasticity/anisotropy.md)
- [associated flow rule](/plasticity/associated-flow-rule.md)
- [tresca yield criterion](/plasticity/tresca-yield-criterion.md)
- [biaxial tensile test](/testing_characterisation/biaxial-tensile-test.md)
- [biaxial stress state](/plasticity/biaxial-stress-state.md)
- [crystallographic texture](/hardening_microstructure/crystallographic-texture.md)
- [r-value](/plasticity/r-value.md)

[^R0033]: Frequently used Anisotropic Yield Criteria for Sheet Metal Applications: A Review (2016), p. 2, 3
[^R0035]: An anisotropic yield criterion for sheet metals (2004), p. 3, 4
[^R0041]: Recent Anisotropic Yield Criteria for Sheet Metals (2002), p. 7, 8
[^R0042]: A New Yield Criterion for Orthotropic Sheet Metals under Plane-Stress Conditions (2000), p. 7, 8
[^R0055]: Advanced Failure Prediction Methods in Sheet Metal Forming - 5th Forming Technology Forum Zurich 2012 Proceedings (2012), p. 146, 147, 148, 149
[^R0057]: Analysis of formability of advanced high strength steel sheets with phenomenologically based failure criteria with separate treatment of instability, shear and normal fracture (2011), p. 6
[^R0106]: A Method for Direct Measurement of Multiaxial Stress-Strain Curves in Sheet Metal (2007), p. 1
[^R0132]: Mechanics of Sheet Metal Forming, Week 3 Lecture 6: Sheet Deformation in Plane Stress (), p. 9, 12
[^R0278]: Innovative experimental setup for the investigation of material models with regard to strain hardening behavior (2023), p. 3
[^R0286]: Differential Hardening in Sheet Metal Under Biaxial Loading: A Theoretical Framework (1992), p. 1, 2, 4
[^R0290]: Effect of continuous and discontinuous non-proportional loadings on formability of DX54 sheet material (2024), p. 13
[^R0318]: Determination of flow stress for sheet metal forming using the viscous pressure bulge (VPB) test (2004), p. 5
[^R0342]: Damage in sheet metal forming: prediction of necking phenomenon (2001), p. 5, 6, 9, 10, 11
[^R0407]: Multiscale Modelling in Sheet Metal Forming (ed. D. Banabic) (2016), p. 70, 71, 100, 108, 116, 117, 119, 120, 121, 124, 256, 260, 288, 289, 290, 297
[^R0412]: Mechanics of Sheet Metal Forming (NPTEL course playlist, NOC) (2024), p. 45, 46, 47, 53, 54, 58, 59, 76, 77, 96, 235, 236
[^R0430]: Review of warm forming of aluminum-magnesium alloys (2008), p. 7
[^R0455]: Friction and Lubrication in Sheet Metal Forming (1978), p. 101, 106, 225
[^R0456]: Drawbead Forces in Sheet Metal Forming (1978), p. 99, 100, 106, 225
[^R0567]: Appendix A1 Yielding in three dimensional s - in Mechanics of Sheet Metal Forming, 2nd ed. (Z. Marciniak, J.L. Duncan, S.J. Hu) (2002), p. 2, 3
