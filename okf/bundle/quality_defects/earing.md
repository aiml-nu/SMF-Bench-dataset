---
type: Defect
title: earing
description: Earing is the wavy rim (ears and valleys) formed on deep-drawn cups, caused by planar anisotropy of the sheet.
tags:
- earing
- planar anisotropy
- deep drawing
- r-value
- ears
- yield criteria
sources:
- id: R0045
  resource: /references/R0045.md
  title: Study of Anisotropic Behavior in Sheet Metal Forming
- id: R0048
  resource: /references/R0048.md
  title: A non-associated constitutive model based on yld2004-18p yield criterion and its applications on sheet metal forming analysis
- id: R0064
  resource: /references/R0064.md
  title: 'Deformation and Fracture Lab Course: Anisotropic and heterogeneous behaviour during plastic deformation'
- id: R0131
  resource: /references/R0131.md
  title: Micromechanical Modeling of the Deformation of HCP Metals
- id: R0144
  resource: /references/R0144.md
  title: Sheet Metal Working (Metal Forming Unit 4.1)
- id: R0317
  resource: /references/R0317.md
  title: 'Applied Metal Forming: Including FEM Analysis'
- id: R0325
  resource: /references/R0325.md
  title: Metal forming processes (lecture slides)
- id: R0327
  resource: /references/R0327.md
  title: Mechanical Metallurgy of Flat-Rolled Metal Products (Chapter 1) in Handbook of Metalforming Processes
- id: R0353
  resource: /references/R0353.md
  title: Simulation of metal forming - Visualization of invisible phenomena in the digital era
- id: R0389
  resource: /references/R0389.md
  title: Analysis of Wrinkling in Deep Drawing Processes
- id: R0407
  resource: /references/R0407.md
  title: Multiscale Modelling in Sheet Metal Forming (ed. D. Banabic)
- id: R0409
  resource: /references/R0409.md
  title: Plastic anisotropy and the role of non-basal slip in magnesium alloy AZ31B
- id: R0412
  resource: /references/R0412.md
  title: Mechanics of Sheet Metal Forming (NPTEL course playlist, NOC)
- id: R0416
  resource: /references/R0416.md
  title: 'Superior light metals by texture engineering: Optimized aluminum and magnesium alloys for automotive applications'
- id: R0500
  resource: /references/R0500.md
  title: Prediction of six or eight ears in a drawn cup based on a new anisotropic yield function
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Earing is the wavy rim that forms at the top edge of a fully drawn cup, appearing as peaks (ears) and valleys in the height profile. It is mainly caused by planar anisotropy of the sheet, expressed through variation of the r-value with direction. The number and height of ears depend on the sheet texture and on the yield model used to describe it.[^R0412][^R0412][^R0407][^R0500][^R0045]

# Key facts

### Causes
- Earing is caused by planar anisotropy, expressed as delta R or delta r.[^R0412][^R0407]
- Strong planar variation of r-value causes earing in cold drawn shapes; this is expected for AZ31B given its high in-plane anisotropy.[^R0409]
- Earing profiles are typical of materials with anisotropic yielding and serve as a rough measure of anisotropy.[^R0131]
- Earing increases significantly as the planar anisotropy of the sheet increases.[^R0317]
- Earing was described as the classical signature of crystallographic texture.[^R0407]

### Ear positions and number
- Positive planar anisotropy produces ears at 0 and 90 degrees to rolling direction; negative planar anisotropy produces ears at 45 degrees.[^R0327]
- Textures with maxima at 45 degrees to rolling direction give ears at 45 degrees and minima at 0/90 degrees, while Cube texture gives the opposite 0/90 ears.[^R0416]
- The number of ears is linked to the number of maxima and minima in the r-value directionality.[^R0500]
- Peaks of the earing profile correspond to minima of the r-value directionality and valleys to maxima, so the profile is a mirror image of the r-value directionality about the transverse direction.[^R0500]
- Earing may show more than four ears.[^R0325]
- In AA2090-T3 cup drawing the experimental ear peak was at about 50 degrees from rolling direction.[^R0048]
- Experimentally, AA5042-H2 cups formed eight ears at the final stage.[^R0389]
- Hill 1948 can describe only materials forming four ears in axisymmetric deep drawing.[^R0353]
- Advanced yield criteria with many parameters can reproduce six or eight ears in cylindrical cup deep drawing.[^R0353][^R0500]

### Dependence on yield model
- Earing amplitude and peak positions depend on the yield function used in simulation.[^R0045]
- Hill quadratic and Yld2000-2d predict earing peak and valley locations but underestimate amplitude; Mises cannot predict earing because it ignores anisotropy.[^R0045]
- Conventional phenomenological yield functions typically predict only four ears for aluminum sheet.[^R0500]
- Yld2000-2D predicted only four ears where CPB06ex2 predicted eight ears for AA5042-H2.[^R0389]
- The BBC2008-16p model predicts the correct ear count for AA2090.[^R0389]
- Different anisotropic parameter sets gave different numbers and heights of ears, so the parameter set should be selected against experimental cup profiles.[^R0131]
- Texture-based models predicted correctly positioned ears, whereas mechanical calibration predicted ears at 45 degrees from RD.[^R0407]

### Effect of texture
- A sharper initial mid-plane texture produced excessively pronounced ears in cup drawing simulations.[^R0407]
- Weak texture with low planar anisotropy reduces earing propensity in magnesium sheet.[^R0416]
- In 3004 aluminum alloy, earing is minimized by a strong cube texture from hot rolling, balancing the 0/90 degree tendency against the 45 degree tendency from cold rolling.[^R0327]
- Balancing opposing anisotropy from hot-rolling texture and Cube recrystallization texture can give an almost even cup rim profile in wheel disk deep drawing.[^R0416]

### Consequences
- Earing wastes material because the edge must be trimmed.[^R0064][^R0317][^R0144]
- High ears wrinkle and cause excessive die wear when pulled through the punch-die gap.[^R0317]

### Tension with drawability
- Deep drawing needs high r to prevent premature necking and failure, but earing must also be minimised.[^R0064]
- Tendency to earing decreases as the planar anisotropy index approaches zero.[^R0064]
- Delta R should be kept small to avoid earing problems.[^R0412]

# Equations
- Degree of earing: $h = \frac{h_e - h_d}{0.5(h_e + h_d)} \times 100\%$, where $h_e$ is the ear height and $h_d$ the minimum height between ears.[^R0317]
- Average relative error of predicted cup heights: $E_{ave}=\frac{1}{N}\sum_{i=1}^{N}\left|\frac{h_i^{pr}}{h_i^{ex}}-1\right|$, where $N$ is the number of measured positions, $h_i^{pr}$ the predicted cup height and $h_i^{ex}$ the measured cup height at position $i$.[^R0048]

# Related concepts

- [plastic anisotropy](/plasticity/plastic-anisotropy.md)
- [deep drawing](/process_design_simulation/deep-drawing.md)
- [r-value](/plasticity/r-value.md)
- [planar anisotropy](/plasticity/planar-anisotropy.md)
- [cup drawing](/process_design_simulation/cup-drawing.md)
- [anisotropy](/plasticity/anisotropy.md)
- [yield function](/plasticity/yield-function.md)
- [plastic strain ratio](/plasticity/anisotropy-coefficient-r.md)
- [normal anisotropy](/plasticity/normal-anisotropy.md)
- [yield criterion](/plasticity/yield-criterion.md)
- [lankford parameter](/plasticity/lankford-parameter.md)
- [limiting draw ratio](/formability_failure/limiting-draw-ratio.md)

[^R0045]: Study of Anisotropic Behavior in Sheet Metal Forming (2024), p. 1, 12
[^R0048]: A non-associated constitutive model based on yld2004-18p yield criterion and its applications on sheet metal forming analysis (2025), p. 1, 9
[^R0064]: Deformation and Fracture Lab Course: Anisotropic and heterogeneous behaviour during plastic deformation (2013), p. 4
[^R0131]: Micromechanical Modeling of the Deformation of HCP Metals (2008), p. 80, 81
[^R0144]: Sheet Metal Working (Metal Forming Unit 4.1) (), p. 52
[^R0317]: Applied Metal Forming: Including FEM Analysis (2010), p. 459, 460
[^R0325]: Metal forming processes (lecture slides) (), p. 80
[^R0327]: Mechanical Metallurgy of Flat-Rolled Metal Products (Chapter 1) in Handbook of Metalforming Processes (1999), p. 48, 50
[^R0353]: Simulation of metal forming - Visualization of invisible phenomena in the digital era (2022), p. 5, 6
[^R0389]: Analysis of Wrinkling in Deep Drawing Processes (2019), p. 10, 11, 12
[^R0407]: Multiscale Modelling in Sheet Metal Forming (ed. D. Banabic) (2016), p. 69, 116, 117
[^R0409]: Plastic anisotropy and the role of non-basal slip in magnesium alloy AZ31B (2005), p. 4, 23
[^R0412]: Mechanics of Sheet Metal Forming (NPTEL course playlist, NOC) (2024), p. 28, 35, 276, 278, 291
[^R0416]: Superior light metals by texture engineering: Optimized aluminum and magnesium alloys for automotive applications (2013), p. 12, 18, 19
[^R0500]: Prediction of six or eight ears in a drawn cup based on a new anisotropic yield function (2006), p. 2, 3, 14, 16, 17
