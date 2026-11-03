---
type: Phenomenon
title: localized necking
description: Localized necking is a thin, narrow-band thinning instability in sheet metal that precedes fracture and sets the forming limit.
tags:
- localized necking
- sheet forming
- forming limit
- instability
- strain localization
- formability
sources:
- id: R0055
  resource: /references/R0055.md
  title: Advanced Failure Prediction Methods in Sheet Metal Forming - 5th Forming Technology Forum Zurich 2012 Proceedings
- id: R0057
  resource: /references/R0057.md
  title: Analysis of formability of advanced high strength steel sheets with phenomenologically based failure criteria with separate treatment of instability, shear and normal fracture
- id: R0285
  resource: /references/R0285.md
  title: Plastic Instability of Sheet Metals under Simple and Complex Strain Paths
- id: R0320
  resource: /references/R0320.md
  title: Forming Limit Diagram (FLD) for sheet metal forming applications
- id: R0330
  resource: /references/R0330.md
  title: Localized necking in thin sheets
- id: R0332
  resource: /references/R0332.md
  title: Plastic Instability and Fracture in Sheets Stretched over Rigid Punches
- id: R0337
  resource: /references/R0337.md
  title: 'Investigation and comparative analysis of plastic instability criteria: Application to forming limit diagrams'
- id: R0407
  resource: /references/R0407.md
  title: Multiscale Modelling in Sheet Metal Forming (ed. D. Banabic)
- id: R0412
  resource: /references/R0412.md
  title: Mechanics of Sheet Metal Forming (NPTEL course playlist, NOC)
- id: R0507
  resource: /references/R0507.md
  title: Comparative Investigation of the Experimental Determination of AA5086 FLCs under Different Necking Criteria
- id: R0579
  resource: /references/R0579.md
  title: 'Chapter 8: sheetmetal formability tests - in Metal Forming Analysis (R.H. Wagoner, J.-L. Chenot)'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Localized necking is strain localization into a narrow neck, roughly one sheet thickness wide, in which thinning concentrates and uniform straining terminates. It is a through-thickness instability that precedes rupture and generally determines the forming limit of sheet metal. It occurs along a direction of zero extension, which requires a negative minor in-plane strain increment.[^R0332][^R0320][^R0407][^R0412]

# Key facts

### Onset and failure criteria
- Localized necking or fracture is decided by the sign of the smaller in-plane principal strain increment at a potential failure site: negative indicates localized necking, positive indicates fracture.[^R0332]
- Failure by localized necking is recognised from the strain state at the beginning of localized necking, which precedes actual rupture.[^R0055]
- The strain at localized necking lies between the uniform elongation and the total elongation in a tensile test.[^R0320]
- The formability or forming limit is in most materials and processes determined by the onset of localized necking.[^R0407]
- Formability of metal sheets is generally limited by localized necking, an instability by tension.[^R0057][^R0507]
- Localized necking determines the maximum allowable strain in sheet metal forming.[^R0337]
- In industrial stampings the maximum allowable strains are governed by localized necking rather than diffuse necking, so diffuse necking limit curves have little practical interest.[^R0285]
- In sheet tension, through-thickness thinning or localized necking usually occurs after diffuse necking, and for wide specimens it mainly determines the limit strain.[^R0579]
- For a power-law material, the maximum possible uniform strain before localized necking can be estimated as within about 15% of the strain-hardening exponent n.[^R0332]

### Geometry and zero extension
- Localized necking requires that non-deforming material beside the neck undergo no extension along the neck, which is possible only if the minor strain increment is negative (stress ratio below 1/2 for isotropic sheet).[^R0332]
- Hill showed localized necking follows a zero-extension direction when minor strain is less than or equal to zero; no such direction exists for positive minor strain.[^R0579][^R0285]
- Within a developed localized neck a plane strain state exists with zero extension along the neck length.[^R0407]
- For uniaxial tension in an isotropic sheet the neck angle is about 54 degrees 44 minutes to the major stress axis, rising to 90 degrees at stress ratio 1/2 (plane strain).[^R0332][^R0412]
- The neck and the uniform region must share the same strain increment along the neck.[^R0412]
- Localized necking is modelled as a straight material band in the sheet plane whose normal lies at angle theta to the major principal direction.[^R0337]
- Localized necking cannot be expected when the sheet is securely clamped in punch stretching because the minor strain is positive everywhere.[^R0332]

### Shear band behaviour
- Under uniaxial tension the localized neck forms a shear-band-like zone whose inclination follows Hill's condition only where thickness distribution is homogeneous.[^R0055]
- Hill's shear band rotation applies only to thin, homogeneously thinning specimens; for thick sheets with pronounced diffuse necking or strong local thinning (e.g. Nakajima punch pole) the neck forms at the position predetermined by the thickness distribution.[^R0055]

### Biaxial stretching
- Under biaxial stretching there is no line of zero extension, so Hill's description does not predict neck onset, yet sheets are observed to fail by localized necking.[^R0330]
- Under biaxial stretching localization appears as very local diffuse thinning, sometimes with fracture at about 45 degrees.[^R0055]
- The authors of one study argue that localized necking of a uniform homogeneous sheet under biaxial stretching is impossible with smooth-yield-locus flow theories, supporting vertex formation on the yield locus.[^R0330]
- Necking under biaxial stretching can be explained as a bifurcation from uniform deformation, without abrupt stress-strain changes or pre-existing macroscopic inhomogeneities.[^R0330]
- The predicted onset of necking depends strongly on the material constitutive description, and the instability is very sensitive to these details.[^R0330]
- For biaxial strain paths (beta greater than 0) no zero-extension direction exists, which delays neck growth.[^R0412]

### Comparison with diffuse necking and other observations
- Localized necking is caused by through-thickness instability and gives severe local thickness reduction close to fracture, whereas diffuse necking is an in-plane instability reached at maximum engineering stress.[^R0320]
- Localized neck width is of the order of sheet thickness, while diffuse neck size is of the order of sample width.[^R0407]
- Localized necking can cause failure at a lower average strain than a more uniform test, so strain ratings based on one-inch gage averages can be non-conservative when necking is present.[^R0332]
- In AHSS deep drawing tests, formability was almost always limited by necking instability rather than in-plane shear fracture.[^R0057]
- Time-dependent methods may detect diffuse necking rather than localized necking, which yields conservative forming limit curves for AA5086.[^R0507]
- Localized necking is the basis of the forming limit curve, which is generally governed by localized necking associated with ductile fracture.[^R0320]

# Equations
- Orientation of the localized neck relative to principal axis 1: $\tan\alpha = \left(-\frac{d\varepsilon_2}{d\varepsilon_1}\right)^{1/2}$, where $\alpha$ is the neck angle, $d\varepsilon_1$ and $d\varepsilon_2$ are the principal strain increments; for isotropic material ($R=1$).[^R0332]
- Zero extension condition along the neck: $d\varepsilon_Y = d\varepsilon_1\cos^2\theta + d\varepsilon_2\sin^2\theta = 0$, where $\theta$ is the angle between the neck direction and the major principal stress, and $d\varepsilon_1$, $d\varepsilon_2$ are principal strain increments.[^R0412]

# Practical guidance
- Use the onset of localized necking, not diffuse necking, as the limit for maximum allowable strain in stampings.[^R0285][^R0337]
- Be aware that strain ratings from one-inch gage averages can be non-conservative when necking is present.[^R0332]

# Related concepts

- [forming limit diagram](/formability_failure/forming-limit-diagram.md)
- [diffuse necking](/formability_failure/diffuse-necking.md)
- [forming limit curve](/formability_failure/forming-limit-curve.md)
- [ductile fracture](/formability_failure/ductile-fracture.md)
- [Marciniak-Kuczynski model](/formability_failure/marciniak-kuczynski-model.md)
- [strain localization](/formability_failure/strain-localization.md)
- [hill's criterion](/formability_failure/hill-s-criterion.md)
- [marciniak kuczynski theory](/formability_failure/marciniak-kuczynski-theory.md)
- [uniform elongation](/formability_failure/uniform-elongation.md)
- [yield vertex](/plasticity/yield-vertex.md)
- [hill necking criterion](/formability_failure/hill-necking-criterion.md)
- [stress ratio](/plasticity/stress-ratio.md)

[^R0055]: Advanced Failure Prediction Methods in Sheet Metal Forming - 5th Forming Technology Forum Zurich 2012 Proceedings (2012), p. 8, 10, 11
[^R0057]: Analysis of formability of advanced high strength steel sheets with phenomenologically based failure criteria with separate treatment of instability, shear and normal fracture (2011), p. 2, 11
[^R0285]: Plastic Instability of Sheet Metals under Simple and Complex Strain Paths (1984), p. 1
[^R0320]: Forming Limit Diagram (FLD) for sheet metal forming applications (2021), p. 1
[^R0330]: Localized necking in thin sheets (1975), p. 1, 15
[^R0332]: Plastic Instability and Fracture in Sheets Stretched over Rigid Punches (1961), p. 7, 17, 18, 19, 59, 61, 74, 75
[^R0337]: Investigation and comparative analysis of plastic instability criteria: Application to forming limit diagrams (2014), p. 2, 7
[^R0407]: Multiscale Modelling in Sheet Metal Forming (ed. D. Banabic) (2016), p. 205, 206
[^R0412]: Mechanics of Sheet Metal Forming (NPTEL course playlist, NOC) (2024), p. 134, 135, 136
[^R0507]: Comparative Investigation of the Experimental Determination of AA5086 FLCs under Different Necking Criteria (2021), p. 1, 8, 9
[^R0579]: Chapter 8: sheetmetal formability tests - in Metal Forming Analysis (R.H. Wagoner, J.-L. Chenot) (2001), p. 22, 23
