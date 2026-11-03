---
type: Property
title: anisotropy
description: Direction dependence of sheet metal yield, flow and elastic properties, arising from crystallographic texture, rolling, or manufacturing history, which must be captured by the yield model.
tags:
- anisotropy
- yield locus
- r-value
- texture
- springback
- earing
sources:
- id: R0034
  resource: /references/R0034.md
  title: Influences of Yield Criteria on Stress Based Forming Limit Diagram of DP980 Steel
- id: R0045
  resource: /references/R0045.md
  title: Study of Anisotropic Behavior in Sheet Metal Forming
- id: R0046
  resource: /references/R0046.md
  title: An Evolutionary Yield Function Model Based on Plastic Work and Non-Associated Flow Rule
- id: R0048
  resource: /references/R0048.md
  title: A non-associated constitutive model based on yld2004-18p yield criterion and its applications on sheet metal forming analysis
- id: R0055
  resource: /references/R0055.md
  title: Advanced Failure Prediction Methods in Sheet Metal Forming - 5th Forming Technology Forum Zurich 2012 Proceedings
- id: R0057
  resource: /references/R0057.md
  title: Analysis of formability of advanced high strength steel sheets with phenomenologically based failure criteria with separate treatment of instability, shear and normal fracture
- id: R0061
  resource: /references/R0061.md
  title: Analysis Tool of Failure Criteria Validation Using Experimental Data in Engineering Material Safety Assessment
- id: R0084
  resource: /references/R0084.md
  title: Springback and compensation in sheet metal forming reconsidered as an ill-posed problem
- id: R0094
  resource: /references/R0094.md
  title: 'Microstructure-based Description of the Deformation of Metals: Theory and Application'
- id: R0095
  resource: /references/R0095.md
  title: On the distortion of yield surface under complex loading paths in sheet metal forming
- id: R0100
  resource: /references/R0100.md
  title: Yield Surface Identification of Functional Materials and Its Evolution Reflecting Deformation History under Complex Loadings
- id: R0117
  resource: /references/R0117.md
  title: Plane strain slip line theory for anisotropic rigid/plastic materials
- id: R0136
  resource: /references/R0136.md
  title: The theory of plane plastic strain for anisotropic metals
- id: R0152
  resource: /references/R0152.md
  title: 'ME-215 Engineering Materials and Processes, Chapter 17: Sheet-Forming Processes'
- id: R0290
  resource: /references/R0290.md
  title: Effect of continuous and discontinuous non-proportional loadings on formability of DX54 sheet material
- id: R0318
  resource: /references/R0318.md
  title: Determination of flow stress for sheet metal forming using the viscous pressure bulge (VPB) test
- id: R0321
  resource: /references/R0321.md
  title: Introduction to Sheet Metal Forming Processes
- id: R0327
  resource: /references/R0327.md
  title: Mechanical Metallurgy of Flat-Rolled Metal Products (Chapter 1) in Handbook of Metalforming Processes
- id: R0368
  resource: /references/R0368.md
  title: Concept of Strain Hardening and Effects of Mechanical Working
- id: R0398
  resource: /references/R0398.md
  title: Springback in High Strength Anisotropic Steel
- id: R0407
  resource: /references/R0407.md
  title: Multiscale Modelling in Sheet Metal Forming (ed. D. Banabic)
- id: R0438
  resource: /references/R0438.md
  title: A review on forming techniques for manufacturing lightweight complex-shaped aluminium panel components
- id: R0451
  resource: /references/R0451.md
  title: Springback prediction and validation in hot forming of a double-curved component in alloy 718
- id: R0456
  resource: /references/R0456.md
  title: Drawbead Forces in Sheet Metal Forming
- id: R0488
  resource: /references/R0488.md
  title: 'Hydroforming highlights: sheet hydroforming and tube hydroforming'
- id: R0490
  resource: /references/R0490.md
  title: Roll Forming Handbook
- id: R0502
  resource: /references/R0502.md
  title: 'Thermo-mechanical sheet metal forming of aero engine components in Ti-6Al-4V, Part 1: Material characterisation'
- id: R0565
  resource: /references/R0565.md
  title: 8 Cylindrical deep drawing - in Mechanics of Sheet Metal Forming, 2nd ed. (Z. Marciniak, J.L. Duncan, S.J. Hu)
- id: R0572
  resource: /references/R0572.md
  title: Index - in Mechanics of Sheet Metal Forming, 2nd ed. (Z. Marciniak, J.L. Duncan, S.J. Hu)
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Anisotropy is the dependence of sheet metal mechanical properties on loading direction, such as yield stress, flow behaviour, elastic modulus and r-value. It arises mainly from preferred crystallographic orientation or fibrous texture produced by rolling, and from manufacturing history such as layer-by-layer build or machining. Anisotropy can itself evolve with plastic deformation, so yield models must represent both initial and induced anisotropy. [^R0045][^R0095][^R0100][^R0368]

# Key facts

### Origins
- Repeated rolling can develop fibrous structure or preferred orientation from crystallization, producing direction-dependent properties. [^R0045]
- Rolling textures produce anisotropic R-values (deformation anisotropy) and anisotropic yield stresses (stress anisotropy). [^R0048]
- Rolling hardens the sheet surface and orients fibres in the rolling direction, causing directional response in the plane. [^R0321]
- Mechanical working can make the product highly anisotropic, and grains oriented in a particular direction produce directional properties. [^R0368]
- In AM SS316L the anisotropy arises from the layer-by-layer build; in wrought material it arises from texture and manufacturing. [^R0100]
- Two ED split basal textures are present in as-received CP-Ti, and tension or torsional pre-deformation shifts c-axis orientations, changing the yield response. [^R0100]
- Anisotropy is attributed to preferred orientation of grain texture and is assumed to have three mutually orthogonal planes of symmetry at every point. [^R0136]
- High strength steels tend to show more significant anisotropy in elastic properties and yield stresses. [^R0398]

### Measured values
- Printed SS316L: horizontal specimens gave 9.5% higher yield strength, 8% higher UTS and 82% higher elongation than vertical ones. [^R0100]
- Printed SS316L yield surface axis ratios were 1.44 to 1.58, below the HMH isotropic value of 1.73. [^R0100]
- As-received CP-Cu yield ellipse axis ratios were 1.34 and 1.37, below the isotropic von Mises-Huber value of 1.73. [^R0100]
- Young's modulus of as-received CP-Cu varies by about 4-5 GPa across directions. [^R0100]
- Steel study: yield stress ranged from about 390 to 438 MPa with angle to rolling direction (392 MPa in roller direction, 438 MPa transverse). [^R0398]
- Steel study Lankford parameters were 0.724 at 0 degrees, 0.903 at 45 degrees and 1.107 at 90 degrees. [^R0398]
- Alloy 1 Young's modulus varies by 19.3% between 0 and 90 degrees to rolling at room temperature; alloy 2 varies by at most 2.3% at RT, 3.8% at 400 °C and 3.9% at 560 °C. [^R0502]
- Initial yield stress and Lankford parameters of Ti-6Al-4V depend on in-plane direction. [^R0502]
- Single crystal iron elastic modulus varies from about 41 x 10^6 psi in [111] to 19 x 10^6 psi in [100]. [^R0327]
- Alloy 718 yield stress and Lankford coefficient vary with rolling direction (L, D at 45°, T at 90°) across 20-1000 °C. [^R0451]
- Tensile strength and elongation of coil steel vary with angle to rolling direction. [^R0490]

### Effects on forming
- Anisotropy causes earing and wall fracture in deep drawing, and differences in strength, hardness and ductility with direction. [^R0045][^R0048]
- In circular blanking an originally circular punch gives an oval product. [^R0048]
- Deformation anisotropy dominates cup height in circular cup drawing; stress anisotropy (yield function choice) dominates thickness strain shape in hole expansion. [^R0048]
- Tensile specimens cut in different directions give different results; stronger anisotropy gives larger differences. [^R0055]
- Varying r between 0.6 and 1.6 had very small influence on dome thickness versus height and no significant effect on dome radius, yet biaxial bulge pressure increases with r, so biaxial flow stress changes considerably. [^R0318]
- Rolling texture increased normal fracture risk at the punch corner when parallel to rolling direction, and changed shear fracture risk depending on orientation. [^R0057]
- Prediction of forming limits is highly sensitive to small variations in the direction of plastic flow set by yield surface anisotropy. [^R0407]
- Springback of an anisotropic sheet depends on cutting or orientation angle relative to rolling directions and can exceed bounds predicted for isotropic materials. [^R0398][^R0084]
- High Lankford ratios reduce sheet thinning during stamping. [^R0321]
- For R greater than 1 the yield locus is elongated along the diagonal, strengthening the cup wall and increasing the limiting drawing ratio. [^R0565]
- The r-value in the hoop direction affects maximum internal pressure in tube bulging, while longitudinal r-value affects maximum expansion ratio. [^R0488]
- Ignoring anisotropy can produce poorly formed or cracked aluminium sheets. [^R0045]
- For steel and some aluminium the Lankford coefficient tends to decrease as plastic strain increases. [^R0321]
- Degree of strain anisotropy tends to weaken with temperature, except at 1000 °C where stress anisotropy increases in alloy 718. [^R0451]
- For magnesium AZ31B the CBP05 study found tension-compression asymmetry and anisotropy mattered less than strain-rate sensitivity for elevated-temperature forming limits. [^R0055]
- Q&P 980 steel shows mild anisotropy while niobium is highly anisotropic. [^R0046]

### Modelling
- Isotropic yield criteria assume uniform properties in all directions, while anisotropic criteria account for texture, grain orientation and prior deformation history. [^R0100]
- Hill's anisotropic theory modifies the von Mises criterion, assumes three orthogonal symmetry planes, no Bauschinger effect, and no hydrostatic stress influence on yielding. [^R0456]
- Tensile tests at 0, 45 and 90 degrees to rolling are needed to find r values for orthotropic theory. [^R0456]
- Hill 1948 and Yld89 use anisotropy coefficients identified from directional yield stresses and r-values. [^R0034]
- The Hill quadratic yield function is unsuitable for highly anisotropic aluminium alloys; Yld2004 and Yld2000 give better earing prediction, with Yld2000 improving on Hill 48 for AA6111-T4. [^R0438]
- Tsai-Hill and Tsai-Wu were developed for anisotropic, direction-dependent properties of composites. [^R0061]
- Highly oriented materials such as single crystals or fibre composites typically have yield contours with corners and flat segments. [^R0117]
- Empirical constitutive laws in commercial packages give limited access to anisotropy and do not account for texture evolution. [^R0094]
- Hill 1948 was used to describe DX54 yield behaviour under non-proportional loading. [^R0290]
- Anisotropic thermo-mechanical data were key to accurate shape deviation prediction in hot forming of Ti-6Al-4V. [^R0451]

### Notes on the r-value
- The r-value is the ratio of width strain to thickness strain in a tensile test; isotropic material has r = 1. [^R0318]
- The R-value is used to fit yield loci; ISO 10113 suggests averaging between 8 and 12 percent strain, but for forming limit calculation only the yield locus just before failure is meaningful. [^R0055]
- Normal and planar anisotropy both relate directly to deep drawability. [^R0327][^R0572]

# Equations
- $r=\frac{\varepsilon_w}{\varepsilon_t}$ where $r$ is the Lankford anisotropy ratio, $\varepsilon_w$ the width strain and $\varepsilon_t$ the thickness strain in a tensile test. [^R0318]
- $\sigma = E\varepsilon^e = E(\varepsilon^T-\varepsilon^p)$ where $\sigma$ is uniaxial stress, $E$ Young's modulus, $\varepsilon^e$ elastic strain, $\varepsilon^T$ total strain and $\varepsilon^p$ plastic strain. [^R0438]

# Practical guidance
- Strain analysis can be used to determine the best orientation for forming. [^R0152]
- Sheet properties vary with orientation, which affects the choice of forming orientation. [^R0152]
- Anisotropic materials require customised loading conditions and accurate yield models to predict mechanical behaviour. [^R0100]
- Accurately predicting anisotropy can improve forming quality. [^R0045]

# Related concepts

- [yield criterion](/plasticity/yield-criterion.md)
- [r-value](/plasticity/r-value.md)
- [springback](/springback_residual/springback.md)
- [yield locus](/plasticity/yield-locus.md)
- [texture](/hardening_microstructure/texture.md)
- [yield surface](/plasticity/yield-surface.md)
- [earing](/quality_defects/earing.md)
- [lankford coefficient](/plasticity/lankford-coefficient.md)
- [yield function](/plasticity/yield-function.md)
- [deep drawing](/process_design_simulation/deep-drawing.md)
- [yield stress](/plasticity/yield-stress.md)
- [lankford parameter](/plasticity/lankford-parameter.md)

[^R0034]: Influences of Yield Criteria on Stress Based Forming Limit Diagram of DP980 Steel (2015), p. 1, 5
[^R0045]: Study of Anisotropic Behavior in Sheet Metal Forming (2024), p. 1
[^R0046]: An Evolutionary Yield Function Model Based on Plastic Work and Non-Associated Flow Rule (2019), p. 4
[^R0048]: A non-associated constitutive model based on yld2004-18p yield criterion and its applications on sheet metal forming analysis (2025), p. 1, 10, 12
[^R0055]: Advanced Failure Prediction Methods in Sheet Metal Forming - 5th Forming Technology Forum Zurich 2012 Proceedings (2012), p. 143, 148
[^R0057]: Analysis of formability of advanced high strength steel sheets with phenomenologically based failure criteria with separate treatment of instability, shear and normal fracture (2011), p. 8, 9
[^R0061]: Analysis Tool of Failure Criteria Validation Using Experimental Data in Engineering Material Safety Assessment (2025), p. 3, 5
[^R0084]: Springback and compensation in sheet metal forming reconsidered as an ill-posed problem (2021), p. 4
[^R0094]: Microstructure-based Description of the Deformation of Metals: Theory and Application (2011), p. 9
[^R0095]: On the distortion of yield surface under complex loading paths in sheet metal forming (2014), p. 1
[^R0100]: Yield Surface Identification of Functional Materials and Its Evolution Reflecting Deformation History under Complex Loadings (2025), p. 92, 123, 134, 136, 178, 180, 185, 197
[^R0117]: Plane strain slip line theory for anisotropic rigid/plastic materials (1973), p. 7, 10, 11
[^R0136]: The theory of plane plastic strain for anisotropic metals (1949), p. 2, 3
[^R0152]: ME-215 Engineering Materials and Processes, Chapter 17: Sheet-Forming Processes (), p. 43
[^R0290]: Effect of continuous and discontinuous non-proportional loadings on formability of DX54 sheet material (2024), p. 14
[^R0318]: Determination of flow stress for sheet metal forming using the viscous pressure bulge (VPB) test (2004), p. 4, 5
[^R0321]: Introduction to Sheet Metal Forming Processes (2001), p. 25, 27
[^R0327]: Mechanical Metallurgy of Flat-Rolled Metal Products (Chapter 1) in Handbook of Metalforming Processes (1999), p. 26, 40
[^R0368]: Concept of Strain Hardening and Effects of Mechanical Working (), p. 1
[^R0398]: Springback in High Strength Anisotropic Steel (2000), p. 2, 4, 5, 6, 7
[^R0407]: Multiscale Modelling in Sheet Metal Forming (ed. D. Banabic) (2016), p. 138, 139
[^R0438]: A review on forming techniques for manufacturing lightweight complex-shaped aluminium panel components (2018), p. 18, 19
[^R0451]: Springback prediction and validation in hot forming of a double-curved component in alloy 718 (2021), p. 3, 4, 10, 11
[^R0456]: Drawbead Forces in Sheet Metal Forming (1978), p. 65, 66
[^R0488]: Hydroforming highlights: sheet hydroforming and tube hydroforming (2004), p. 5
[^R0490]: Roll Forming Handbook (2005), p. 178
[^R0502]: Thermo-mechanical sheet metal forming of aero engine components in Ti-6Al-4V, Part 1: Material characterisation (2013), p. 8, 10
[^R0565]: 8 Cylindrical deep drawing - in Mechanics of Sheet Metal Forming, 2nd ed. (Z. Marciniak, J.L. Duncan, S.J. Hu) (2002), p. 6
[^R0572]: Index - in Mechanics of Sheet Metal Forming, 2nd ed. (Z. Marciniak, J.L. Duncan, S.J. Hu) (2002), p. 1, 2
