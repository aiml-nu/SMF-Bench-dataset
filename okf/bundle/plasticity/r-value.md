---
type: Property
title: r-value
description: The Lankford coefficient (r-value), the ratio of width to thickness plastic strain increments in a uniaxial tensile test, measuring a sheet's resistance to thinning and its plastic anisotropy.
tags:
- r-value
- lankford coefficient
- plastic anisotropy
- normal anisotropy
- planar anisotropy
- deep drawability
aliases:
- lankford r-value
- lankford value
- r value
sources:
- id: R0034
  resource: /references/R0034.md
  title: Influences of Yield Criteria on Stress Based Forming Limit Diagram of DP980 Steel
- id: R0035
  resource: /references/R0035.md
  title: An anisotropic yield criterion for sheet metals
- id: R0042
  resource: /references/R0042.md
  title: A New Yield Criterion for Orthotropic Sheet Metals under Plane-Stress Conditions
- id: R0045
  resource: /references/R0045.md
  title: Study of Anisotropic Behavior in Sheet Metal Forming
- id: R0046
  resource: /references/R0046.md
  title: An Evolutionary Yield Function Model Based on Plastic Work and Non-Associated Flow Rule
- id: R0048
  resource: /references/R0048.md
  title: A non-associated constitutive model based on yld2004-18p yield criterion and its applications on sheet metal forming analysis
- id: R0062
  resource: /references/R0062.md
  title: A numerical study of the influence of crystal plasticity modeling parameters on the plastic anisotropy of rolled aluminum sheet
- id: R0064
  resource: /references/R0064.md
  title: 'Deformation and Fracture Lab Course: Anisotropic and heterogeneous behaviour during plastic deformation'
- id: R0302
  resource: /references/R0302.md
  title: 'Strain path dependency in sheet metal: Experiments and models'
- id: R0385
  resource: /references/R0385.md
  title: Analysis of Side-Wall Wrinkling in Deep Drawing Processes
- id: R0403
  resource: /references/R0403.md
  title: 'Metal Forming Processes: Fundamentals (Z. Huda)'
- id: R0407
  resource: /references/R0407.md
  title: Multiscale Modelling in Sheet Metal Forming (ed. D. Banabic)
- id: R0409
  resource: /references/R0409.md
  title: Plastic anisotropy and the role of non-basal slip in magnesium alloy AZ31B
- id: R0412
  resource: /references/R0412.md
  title: Mechanics of Sheet Metal Forming (NPTEL course playlist, NOC)
- id: R0413
  resource: /references/R0413.md
  title: Microstructural control of aluminum sheet used in automotive applications
- id: R0416
  resource: /references/R0416.md
  title: 'Superior light metals by texture engineering: Optimized aluminum and magnesium alloys for automotive applications'
- id: R0455
  resource: /references/R0455.md
  title: Friction and Lubrication in Sheet Metal Forming
- id: R0456
  resource: /references/R0456.md
  title: Drawbead Forces in Sheet Metal Forming
- id: R0500
  resource: /references/R0500.md
  title: Prediction of six or eight ears in a drawn cup based on a new anisotropic yield function
- id: R0550
  resource: /references/R0550.md
  title: Tube and Sheet Metal Forming Processes and Applications (ed. G. Centeno)
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
The r-value, or Lankford coefficient, is the ratio of plastic strain increments (or true strains) in the width and thickness directions of a uniaxial tensile specimen, under constant volume. It is measured at angles to the rolling direction and is the most common metric of sheet plastic anisotropy [^R0062][^R0045][^R0416]. A high r-value indicates strong resistance to thinning and greater deep-drawing capacity [^R0064][^R0550].

# Key facts

### Definition and physical meaning
- r is the ratio of true width strain to true thickness strain for a specimen cut at an angle to the rolling direction; r greater than 1 means width reduction dominates over thinning, and r less than 1 means the opposite [^R0064][^R0500].
- For an isotropic material r equals 1 [^R0064][^R0302][^R0403].
- R-value based anisotropy arises from rolling textures, whereas yield stress differences in different directions measure stress anisotropy [^R0048].
- Thickness strain is hard to measure, so it is obtained from measured width and length strains assuming volume conservation [^R0064][^R0416].

### Typical values
- Non-textured rimming steel r is typically 0.8 to 1.2; Al-killed steel r is typically 1.5 to 1.8 [^R0064].
- DC06 R0 = 1.85, R45 = 2.06, R90 = 2.51 [^R0302]; DC06 R at the uniaxial edge is about 2.5 and constant over the tested strain range [^R0302].
- AA2090-T3 r varies from about 0.21 at 0 degrees to 1.58 at 45 degrees, with r90 of 0.69 [^R0048][^R0500].
- DP980 r values reported: 0.69 at 0 degrees to 1.08 at 60 degrees [^R0048]; 0.8407, 1.0516, 0.9497 at 0, 45, 90 degrees and 1.3335 balanced biaxial at 14% elongation [^R0034]; 0.609, 0.914, 0.749 at 0, 45, 90 degrees [^R0045]; direct R-value 0.8546 in non-necked areas, with 0.8656, 0.8734 and 0.8853 at 0, 45 and 90 degrees [^R0550].
- A6XXX-T4 aluminium: r0 = 0.78, r45 = 0.47, r90 = 0.53 [^R0035][^R0042]. 5754O aluminium: 0.707 at 0 degrees, 0.894 at 45 degrees, 0.956 at 90 degrees [^R0045].
- SPCE steel: r0 = 2.01, r45 = 1.52, r90 = 2.42 [^R0035][^R0042].
- Conventional magnesium alloy sheet shows r between 2 and 4; rare earth textured sheet shows reduced planar anisotropy [^R0416]. Fully annealed AZ31B (O temper) has transverse r above 4 at room temperature [^R0409].
- Killed steel r was measured as 1.42 and rim steel as 0.38 [^R0456].

### Dependence on direction, strain and state
- In textured sheet, r varies strongly with angle to the rolling direction [^R0062][^R0416].
- Lankford values decrease with increasing true strain for each material studied [^R0550]. Killed steel r was constant with strain up to 0.2 for each orientation [^R0455]. Q&P 980 r stayed nearly constant with plastic work, while niobium sheet r varied from about 0.5 to 4 over 0 to 40 MPa plastic work [^R0046].
- The r-values of all sample orientations decrease as temperature rises toward the ductility-increasing range (AZ31B) [^R0409].
- Because r does not depend on the strength parameter s0, it is independent of the actual hardening state when samples are compared [^R0407]; in the Taylor model it is linked to the minimum transverse shear parameter [^R0407].

### Conflicting and conditional observations
- The conventional indirect R-value assumes constant volume, which the authors show is not valid in the necking stage for DP980 and aluminium 6061, and not valid for polymers [^R0550].
- The r value from uniaxial tests is not a sufficient index of anisotropy under different deformation modes; the X value correlates better with formability [^R0456].
- For r-values the orthotropic theory is likely to correlate well only for r between about 1 and 2 (Dillamore) [^R0456][^R0455].
- Original theory predicts a large effect of r on limit strain, but later analysis showed instability strain depends only weakly on r [^R0456][^R0455].
- Whiteley found limiting drawing ratio increases with average r in cylindrical cup drawing [^R0456].
- In steel the forming limit is fairly strongly related to r, while resistance to shrink flanging decreases with increasing r only in aluminium and copper sheets [^R0456].
- Fracture strength under biaxial stretching increases with r in ferrous materials but decreases in aluminium and copper alloys [^R0456].
- In 6000 series sheet, predicted R values from full-constraints texture models follow the orientation trend but not the absolute values [^R0413].
- If R0 is greater than R90 then sigma0 is normally greater than sigma90 under Hill 1948, but some materials do not follow this pattern [^R0412].
- Increasing R elongates the plane stress yield surface unrealistically along the equal biaxial direction [^R0302].
- Automotive specifications limit plastic anisotropy of rolled aluminium sheet because anisotropy degrades formability of stamped parts [^R0062].
- Planar variation of r controls thinning and earing in sheet metals [^R0064][^R0416].
- Accurate earing prediction requires r and flow stress anisotropies to be captured accurately by the yield function [^R0500].
- Anisotropy characterised by r-values versus stress-based yield fits give different forming limit predictions for DP980 [^R0034].
- Twin and tube definitions: for a tube, the Lankford value is the ratio of circumferential strain to wall thickness strain [^R0550].

### Sources differ on r computation
- One study computed r by linear regression of true plastic strains over 8% to 12% axial strain without forcing the fit through the origin, differing from ISO 10113 [^R0062].
- Another removed elastic strain increments (Hooke's law) before taking the width-to-thickness plastic strain increment ratio [^R0046].
- The r-value is typically calculated from true plastic strain ratios at a tensile strain of about 0.1 [^R0416].

# Equations
- $r=\varepsilon_w/\varepsilon_t$ : Lankford r-value, true width strain over true thickness strain in uniaxial tension [^R0500][^R0416].
- $r_\theta=\frac{\ln(w/w_0)}{\ln(e/e_0)}$ : plastic strain ratio for a specimen at angle $\theta$ to rolling direction; $w,w_0$ final and initial width, $e,e_0$ final and initial thickness [^R0064].
- $\varepsilon_e=-\varepsilon_w-\varepsilon_l$ : thickness strain from volume conservation, with $\varepsilon_l$ the true length strain [^R0064][^R0550].
- $r_\theta=\frac{\ln(w/w_0)}{-\ln(w/w_0)-\ln(l/l_0)}$ : r expressed from measured width and length strains [^R0064].
- $r=-\frac{m}{1-m}$ : r from the slope $m$ of the width versus axial plastic strain regression (ISO 10113 relation) [^R0062].
- $r=\frac{q_{min}}{1-q_{min}}$ : Lankford r from the minimising Taylor parameter $q_{min}$ [^R0407].
- $\bar{r}=\frac{r_0+2r_{45}+r_{90}}{4}$ : average r-value, with $r_0,r_{45},r_{90}$ measured at 0, 45 and 90 degrees to rolling direction [^R0064][^R0550][^R0416].
- $\Delta r=\frac{r_0+r_{90}-2r_{45}}{2}$ : planar anisotropy index controlling earing; small values mean less earing [^R0064][^R0416].
- $\frac{\sigma_0}{\sigma_{90}}=\sqrt{\frac{R_0(1+R_{90})}{R_{90}(1+R_0)}}$ : yield strength ratio from $R_0$ and $R_{90}$ under Hill 1948 [^R0412].
- $\sigma_\theta=\sqrt{\frac{1+r}{2}}\,\bar\sigma$ and $\bar\varepsilon_\theta=-\frac{2}{1+r}\bar\varepsilon$ : balanced biaxial stress and thickness strain predicted from average r [^R0456].
- $r(\beta)=1+r_1C_{11}^4+r_2C_{12}^4\sin^2\beta+r_3C_{13}^4\sin^4\beta$ : sheet r versus angle $\beta$ in terms of fourth-order texture coefficients $C$ [^R0407].

# Practical guidance
- For deep drawing, r should be as large as possible because a high r gives strong resistance to thinning [^R0064][^R0550].
- For Hill48 calibration, use directional r-values $r_0$, $r_{45}$, $r_{90}$ under the non-associated flow rule [^R0048][^R0385].
- Under Hill 1948, a tensile test along the rolling direction gives $R_0$, $R_{90}$ and one yield strength, which are sufficient to relate the two yield strengths [^R0412].

# Related concepts

- [anisotropy](/plasticity/anisotropy.md)
- [plastic anisotropy](/plasticity/plastic-anisotropy.md)
- [earing](/quality_defects/earing.md)
- [yield criterion](/plasticity/yield-criterion.md)
- [planar anisotropy](/plasticity/planar-anisotropy.md)
- [crystallographic texture](/hardening_microstructure/crystallographic-texture.md)
- [forming limit diagram](/formability_failure/forming-limit-diagram.md)
- [hill48 yield criterion](/plasticity/hill48-yield-criterion.md)
- [non-associated flow rule](/plasticity/non-associated-flow-rule.md)
- [tensile test](/testing_characterisation/tensile-test.md)
- [anisotropic yield criterion](/plasticity/anisotropic-yield-criterion.md)
- [uniaxial tensile test](/testing_characterisation/uniaxial-tensile-test.md)

[^R0034]: Influences of Yield Criteria on Stress Based Forming Limit Diagram of DP980 Steel (2015), p. 6, 8
[^R0035]: An anisotropic yield criterion for sheet metals (2004), p. 2, 3
[^R0042]: A New Yield Criterion for Orthotropic Sheet Metals under Plane-Stress Conditions (2000), p. 4, 5, 6
[^R0045]: Study of Anisotropic Behavior in Sheet Metal Forming (2024), p. 6, 7, 11
[^R0046]: An Evolutionary Yield Function Model Based on Plastic Work and Non-Associated Flow Rule (2019), p. 5, 6, 19, 25
[^R0048]: A non-associated constitutive model based on yld2004-18p yield criterion and its applications on sheet metal forming analysis (2025), p. 1, 4, 5, 16, 18
[^R0062]: A numerical study of the influence of crystal plasticity modeling parameters on the plastic anisotropy of rolled aluminum sheet (2020), p. 2, 4
[^R0064]: Deformation and Fracture Lab Course: Anisotropic and heterogeneous behaviour during plastic deformation (2013), p. 2, 3, 4
[^R0302]: Strain path dependency in sheet metal: Experiments and models (2009), p. 26, 47, 76, 83
[^R0385]: Analysis of Side-Wall Wrinkling in Deep Drawing Processes (2022), p. 3
[^R0403]: Metal Forming Processes: Fundamentals (Z. Huda) (2024), p. 178
[^R0407]: Multiscale Modelling in Sheet Metal Forming (ed. D. Banabic) (2016), p. 81, 85, 87
[^R0409]: Plastic anisotropy and the role of non-basal slip in magnesium alloy AZ31B (2005), p. 28, 30
[^R0412]: Mechanics of Sheet Metal Forming (NPTEL course playlist, NOC) (2024), p. 283, 284, 285, 288, 290
[^R0413]: Microstructural control of aluminum sheet used in automotive applications (1995), p. 10, 11
[^R0416]: Superior light metals by texture engineering: Optimized aluminum and magnesium alloys for automotive applications (2013), p. 8, 25
[^R0455]: Friction and Lubrication in Sheet Metal Forming (1978), p. 72, 74, 75, 84, 85
[^R0456]: Drawbead Forces in Sheet Metal Forming (1978), p. 37, 38, 39, 66, 67, 72, 73, 74, 75
[^R0500]: Prediction of six or eight ears in a drawn cup based on a new anisotropic yield function (2006), p. 6, 10, 14, 18
[^R0550]: Tube and Sheet Metal Forming Processes and Applications (ed. G. Centeno) (2022), p. 53, 61, 62, 63, 64, 66, 163, 165, 170
