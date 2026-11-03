---
type: Property
title: lankford coefficient
description: The Lankford coefficient (r-value) is the ratio of width to thickness plastic strain in uniaxial tension, used to quantify sheet plastic anisotropy and resistance to thinning.
tags:
- anisotropy
- sheet metal
- r-value
- plastic strain ratio
- formability
- hill 48
aliases:
- Lankford anisotropy coefficient
- Lankford coefficient
- lankford anisotropy coefficient
sources:
- id: R0032
  resource: /references/R0032.md
  title: Yield criteria for anisotropic elasto-plastic metals
- id: R0047
  resource: /references/R0047.md
  title: Stress-Invariants-Based Anisotropic Yield Functions and Its Application to Sheet Metal Plasticity
- id: R0057
  resource: /references/R0057.md
  title: Analysis of formability of advanced high strength steel sheets with phenomenologically based failure criteria with separate treatment of instability, shear and normal fracture
- id: R0058
  resource: /references/R0058.md
  title: Numerical analysis of failure in sheet metal forming with experimental validation
- id: R0063
  resource: /references/R0063.md
  title: Another perspective on elastic and plastic anisotropy of textured metals
- id: R0090
  resource: /references/R0090.md
  title: Compensation of Springback Deformation in Sheet Metal Forming Analysis
- id: R0094
  resource: /references/R0094.md
  title: 'Microstructure-based Description of the Deformation of Metals: Theory and Application'
- id: R0108
  resource: /references/R0108.md
  title: 'On the thermodynamically consistent modeling of distortional hardening: A novel generalized framework'
- id: R0120
  resource: /references/R0120.md
  title: A sheet metal necking formability diagram for nonlinear strain paths
- id: R0283
  resource: /references/R0283.md
  title: 'Multi-strain path deformation behavior of AA6016-T4: Experiments and crystal plasticity modeling'
- id: R0290
  resource: /references/R0290.md
  title: Effect of continuous and discontinuous non-proportional loadings on formability of DX54 sheet material
- id: R0320
  resource: /references/R0320.md
  title: Forming Limit Diagram (FLD) for sheet metal forming applications
- id: R0323
  resource: /references/R0323.md
  title: Comparison between incremental deformation theory and flow rule to simulate sheet-metal forming processes
- id: R0324
  resource: /references/R0324.md
  title: Stress Update Algorithm for Non-Associated Flow Metal Plasticity
- id: R0337
  resource: /references/R0337.md
  title: 'Investigation and comparative analysis of plastic instability criteria: Application to forming limit diagrams'
- id: R0385
  resource: /references/R0385.md
  title: Analysis of Side-Wall Wrinkling in Deep Drawing Processes
- id: R0389
  resource: /references/R0389.md
  title: Analysis of Wrinkling in Deep Drawing Processes
- id: R0407
  resource: /references/R0407.md
  title: Multiscale Modelling in Sheet Metal Forming (ed. D. Banabic)
- id: R0412
  resource: /references/R0412.md
  title: Mechanics of Sheet Metal Forming (NPTEL course playlist, NOC)
- id: R0436
  resource: /references/R0436.md
  title: 'Hot stamping of boron steel sheets with tailored properties: A review'
- id: R0446
  resource: /references/R0446.md
  title: Microstructures, Forming Limit and Failure Analyses of Inconel 718 Sheets for Fabrication of Aerospace Components
- id: R0451
  resource: /references/R0451.md
  title: Springback prediction and validation in hot forming of a double-curved component in alloy 718
- id: R0514
  resource: /references/R0514.md
  title: Criteria for Predicting Skid Line by Simulation
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
The Lankford coefficient, also called the r-value or R-value, is the ratio of width (lateral) to thickness plastic strain measured in a uniaxial tensile test of sheet, typically taken at 0, 45 and 90 degrees to the rolling direction. It characterises plastic anisotropy of sheet, influences the yield surface and formability, and indicates resistance to thinning [^R0063][^R0320][^R0120][^R0407]. Values are often combined into normal and planar anisotropy measures [^R0412][^R0407].

# Key facts

### Definition and interpretation
- The r-value is the ratio of lateral to through-thickness plastic strains from uniaxial stress tests on textured sheet samples [^R0063][^R0120][^R0514].
- Values above one mean width strains dominate and thinning resistance is greater; values below one mean thickness strains dominate [^R0407].
- R = 1 indicates an isotropic material; R greater than 1 resists thinning more and is better for deep drawing [^R0412].
- r values indicate resistance to thinning and help material flow into the die cavity [^R0446].
- Because thickness is very small, the strain-based definition is replaced by one using length and width, since their measurement errors are of the same order [^R0407].
- Measurement is commonly done with digital image correlation or per ASTM E517 [^R0058][^R0290].

### Directional values and anisotropy
- Measured at 0, 45 and 90 degrees to rolling direction, giving r0, r45 and r90 [^R0057][^R0323][^R0385].
- Lankford coefficients were measured from specimens taken every 15 degrees from rolling to transverse direction in one study [^R0047].
- DX54: r0 = 1.53, r45 = 1.08, r90 = 2.16 [^R0290].
- AA5042 sheet: r0 = 0.354, r45 = 1.069, r90 = 1.396 [^R0385].
- Titanium alloy 1.2 mm: r0 = 1.84, r45 = 2.12, r90 = 1.75 by digital image correlation [^R0058].
- AL6061-T6 (1.0 mm): r0 = 0.762, r45 = 0.493, r90 = 0.795, average rn = 0.686, planar anisotropy 0.286; rn well below 1 indicates easier thinning and poorer drawing formability [^R0514].
- IN718 sheet had nearly isotropic r values near 1.0 with planar anisotropy about 0.03, which reduces earing [^R0446].
- Alloy 718 Lankford coefficient: L direction 0.761 at 20 °C and 0.892 at 1000 °C; T direction 0.960 at 20 °C and 1.041 at 1000 °C [^R0451].
- Alloy 718 r values range 0.76-1.04 across 20-1000 °C [^R0451].
- Among alloys studied, only Ti alloys showed high anisotropy with R much higher than 1; most others were near isotropic [^R0320].
- Lankford coefficients of DC06 show anisotropic plastic behaviour even though directional yield stresses are almost isotropic [^R0324].
- Plastic strain ratios below one (normal anisotropy) are associated with anomalous behaviour that non-associated models may capture [^R0324].

### Variation and influencing factors
- For rimmed and killed steels, r-values can vary by up to 40% even though plate thickness is reduced by about 55 to 70 percent [^R0063].
- Angular elastic moduli between rolling and transverse directions give more consistent results than r-values [^R0063].
- Lankford coefficients evolve early in deformation and become nearly constant as the process advances; a change in loading direction reconstructs deformation pathways [^R0063].
- After biaxial pre-strain the R-value was 0.77, about 64% higher than 0.477 after uniaxial pre-strain at 15% effective pre-strain [^R0283].
- Higher strain rates reduced the Lankford coefficient for hot stamping steel [^R0436].
- Materials with a pronounced variation of the Lankford coefficient require uncoupled dynamic and latent hardening for accurate modelling [^R0108].
- Lankford parameters can be determined directly from crystal plasticity finite element simulations [^R0094].
- For AA6016-T4 the equi-biaxial Lankford coefficient used was Rb = 1.05 [^R0047].
- The average Lankford coefficient for aluminium 1050-O sheet in the rolling direction was 1.42 [^R0120].
- For an aluminium alloy in the Nakazima test, r0 = 0.45, r45 = 0.85 and r90 = 0.35 [^R0323].

### Effect on formability and models
- Increasing R (strong texture) enhances formability mainly on the left branch of the FLD, i.e. for loading ratios below zero [^R0320].
- An increase in r0 lowers both sides of the FLD, while increasing r90 mainly raises the left side of the FLD in Hora's criterion predictions [^R0337].
- The Hill quadratic criterion tends to overestimate the variation of yield stress with orientation when Lankford coefficients are used to fit its parameters [^R0032].
- Lankford coefficients enter the Hill 48 anisotropy matrix and define Hill 1948 parameters [^R0057][^R0063].
- Alloy 718 has higher Lankford coefficients than Ti-6Al-4V between 20 and 700 °C in the L direction, suggesting better formability [^R0451].

### Derived anisotropy measures
- Normal anisotropy is the average of r at 0, 45 and 90 degrees; most sources give the weighting as (r0 + 2r45 + r90)/4 [^R0407][^R0412][^R0090].
- Planar anisotropy is (r0 + r90 - 2r45)/2; a small value reduces earing, and most steels have positive values [^R0407][^R0412].
- Planar anisotropy relates to earing amplitude in deep-drawn cups [^R0407].

# Equations
- $r_\theta = \varepsilon_w / \varepsilon_t$ at angle $\theta$ to rolling direction, with $\varepsilon_w$ the plastic width strain and $\varepsilon_t$ the plastic thickness strain [^R0032][^R0412].
- $r = \ln(w/w_0)/\ln(l_0 w_0/(l w))$, with $w_0, w$ initial and final width and $l_0, l$ initial and final gauge length [^R0407][^R0514].
- $\bar{r} = (r_0 + 2r_{45} + r_{90})/4$, the normal anisotropy, where $r_0, r_{45}, r_{90}$ are r-values at 0, 45 and 90 degrees to rolling direction [^R0412][^R0446].
- $\Delta r = (r_0 + r_{90} - 2r_{45})/2$, the planar anisotropy, the variation of r within the sheet plane [^R0412][^R0446].
- $r_0 = H/G$, $r_{90} = H/F$, $r_{45} = (2N-(F+G))/(2(F+G))$ for Hill 1948 constants $F, G, H, N$ in plane stress [^R0389].
- $\alpha = -R/(1+R)$, the uniaxial tension loading ratio for a sheet with Lankford coefficient $R$; equals -0.5 for $R=1$ [^R0320].

# Practical guidance
- Measure r at 0, 45 and 90 degrees to rolling direction and average to obtain normal anisotropy [^R0090].
- Use angular elastic moduli alongside r-values, since they give more consistent results [^R0063].
- Where r varies strongly with pre-strain or orientation, model dynamic and latent hardening separately [^R0108][^R0283].

# Related concepts

- [plastic anisotropy](/plasticity/plastic-anisotropy.md)
- [anisotropy](/plasticity/anisotropy.md)
- [hill 48 yield criterion](/plasticity/hill-48-yield-criterion.md)
- [yield criterion](/plasticity/yield-criterion.md)
- [hill 1948 yield criterion](/plasticity/hill-1948-yield-criterion.md)
- [earing](/quality_defects/earing.md)
- [hill yield criterion](/plasticity/hill-yield-criterion.md)
- [hill 1948 yield function](/plasticity/hill-1948-yield-function.md)
- [forming limit diagram](/formability_failure/forming-limit-diagram.md)
- [anisotropic yield function](/plasticity/anisotropic-yield-function.md)
- [elastic anisotropy](/plasticity/elastic-anisotropy.md)
- [texture](/hardening_microstructure/texture.md)

[^R0032]: Yield criteria for anisotropic elasto-plastic metals (1995), p. 9, 22
[^R0047]: Stress-Invariants-Based Anisotropic Yield Functions and Its Application to Sheet Metal Plasticity (2023), p. 3, 5, 9
[^R0057]: Analysis of formability of advanced high strength steel sheets with phenomenologically based failure criteria with separate treatment of instability, shear and normal fracture (2011), p. 6, 7
[^R0058]: Numerical analysis of failure in sheet metal forming with experimental validation (2001), p. 9
[^R0063]: Another perspective on elastic and plastic anisotropy of textured metals (2021), p. 2, 6, 7
[^R0090]: Compensation of Springback Deformation in Sheet Metal Forming Analysis (2012), p. 6
[^R0094]: Microstructure-based Description of the Deformation of Metals: Theory and Application (2011), p. 9
[^R0108]: On the thermodynamically consistent modeling of distortional hardening: A novel generalized framework (2014), p. 3
[^R0120]: A sheet metal necking formability diagram for nonlinear strain paths (2019), p. 5, 8
[^R0283]: Multi-strain path deformation behavior of AA6016-T4: Experiments and crystal plasticity modeling (2022), p. 9, 10
[^R0290]: Effect of continuous and discontinuous non-proportional loadings on formability of DX54 sheet material (2024), p. 3, 4
[^R0320]: Forming Limit Diagram (FLD) for sheet metal forming applications (2021), p. 2, 3, 8
[^R0323]: Comparison between incremental deformation theory and flow rule to simulate sheet-metal forming processes (2012), p. 5, 14
[^R0324]: Stress Update Algorithm for Non-Associated Flow Metal Plasticity (2012), p. 3, 4
[^R0337]: Investigation and comparative analysis of plastic instability criteria: Application to forming limit diagrams (2014), p. 9
[^R0385]: Analysis of Side-Wall Wrinkling in Deep Drawing Processes (2022), p. 6
[^R0389]: Analysis of Wrinkling in Deep Drawing Processes (2019), p. 23
[^R0407]: Multiscale Modelling in Sheet Metal Forming (ed. D. Banabic) (2016), p. 14, 16, 17
[^R0412]: Mechanics of Sheet Metal Forming (NPTEL course playlist, NOC) (2024), p. 276, 277, 278
[^R0436]: Hot stamping of boron steel sheets with tailored properties: A review (2016), p. 6
[^R0446]: Microstructures, Forming Limit and Failure Analyses of Inconel 718 Sheets for Fabrication of Aerospace Components (2017), p. 3, 8, 9, 16
[^R0451]: Springback prediction and validation in hot forming of a double-curved component in alloy 718 (2021), p. 4, 14
[^R0514]: Criteria for Predicting Skid Line by Simulation (2017), p. 7, 8, 9
