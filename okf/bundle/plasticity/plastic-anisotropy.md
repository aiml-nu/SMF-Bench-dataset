---
type: Phenomenon
title: plastic anisotropy
description: Direction-dependent plastic response of metals and sheet, mainly from crystallographic texture and deformation-induced microstructure, quantified by yield stresses and Lankford r-values.
tags:
- plastic anisotropy
- sheet metal
- r-value
- texture
- yield locus
- earing
sources:
- id: R0013
  resource: /references/R0013.md
  title: Microstructure-informed, predictive crystal plasticity finite element model of fatigue-dwells
- id: R0032
  resource: /references/R0032.md
  title: Yield criteria for anisotropic elasto-plastic metals
- id: R0035
  resource: /references/R0035.md
  title: An anisotropic yield criterion for sheet metals
- id: R0039
  resource: /references/R0039.md
  title: Approximate yield criteria for anisotropic metals with prolate or oblate voids
- id: R0040
  resource: /references/R0040.md
  title: 'Parameter Estimation and Application of Anisotropic Yield Criteria for Cylindrical Aluminum Extrusions: Theoretical Developments and Stereo DIC Measurements'
- id: R0041
  resource: /references/R0041.md
  title: Recent Anisotropic Yield Criteria for Sheet Metals
- id: R0042
  resource: /references/R0042.md
  title: A New Yield Criterion for Orthotropic Sheet Metals under Plane-Stress Conditions
- id: R0044
  resource: /references/R0044.md
  title: 'Formability of Metallic Materials: Plastic Anisotropy, Formability Testing, Forming Limits (front matter)'
- id: R0047
  resource: /references/R0047.md
  title: Stress-Invariants-Based Anisotropic Yield Functions and Its Application to Sheet Metal Plasticity
- id: R0050
  resource: /references/R0050.md
  title: 'Failure of Metals I: Brittle and Ductile Fracture'
- id: R0062
  resource: /references/R0062.md
  title: A numerical study of the influence of crystal plasticity modeling parameters on the plastic anisotropy of rolled aluminum sheet
- id: R0063
  resource: /references/R0063.md
  title: Another perspective on elastic and plastic anisotropy of textured metals
- id: R0064
  resource: /references/R0064.md
  title: 'Deformation and Fracture Lab Course: Anisotropic and heterogeneous behaviour during plastic deformation'
- id: R0068
  resource: /references/R0068.md
  title: Springback
- id: R0131
  resource: /references/R0131.md
  title: Micromechanical Modeling of the Deformation of HCP Metals
- id: R0136
  resource: /references/R0136.md
  title: The theory of plane plastic strain for anisotropic metals
- id: R0325
  resource: /references/R0325.md
  title: Metal forming processes (lecture slides)
- id: R0327
  resource: /references/R0327.md
  title: Mechanical Metallurgy of Flat-Rolled Metal Products (Chapter 1) in Handbook of Metalforming Processes
- id: R0332
  resource: /references/R0332.md
  title: Plastic Instability and Fracture in Sheets Stretched over Rigid Punches
- id: R0354
  resource: /references/R0354.md
  title: Research on Springback Simulation in Rubber Diaphragm Forming of Aircraft U-Shaped Parts Based on Autoform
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
- id: R0456
  resource: /references/R0456.md
  title: Drawbead Forces in Sheet Metal Forming
- id: R0550
  resource: /references/R0550.md
  title: Tube and Sheet Metal Forming Processes and Applications (ed. G. Centeno)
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
Plastic anisotropy is the dependence of plastic properties on direction, arising from grain orientation and microstructure developed by forming. In sheet metal it is typically a consequence of rolling texture and is described by directional yield stresses and Lankford r-values. Initial anisotropy comes from the as-received structure, while induced anisotropy develops with plastic deformation. [^R0032][^R0407][^R0063][^R0136]

# Key facts

### Origin and types
- Virtually all materials used in metal forming are anisotropic, with both as-received anisotropy and anisotropy evolving with plastic deformation. [^R0407]
- Initial anisotropy is present before plastic deformation in structurally anisotropic materials; induced anisotropy develops from plastic deformation and can also appear in initially isotropic materials. [^R0032]
- Plastic flow directionality results from preferred crystallographic orientation, directional distribution of second phases and inclusions, and large plastic deformation reorganising flow along load directions. [^R0063]
- Wrought metals are often plastically anisotropic even when elastically isotropic, and large plastic strains develop texture that increases anisotropy. [^R0050]
- Most polycrystalline metals behave isotropically through averaging over random grains; this fails when a preferred orientation (texture) exists. [^R0064]
- Rolling introduces preferred grain orientation, so plastic properties depend on direction relative to the rolling direction. [^R0412]
- Plastic anisotropy of rolled sheet is largely a function of crystallographic texture, but a dependence on temper has been reported for 6xxx alloys, suggesting slip and hardening also influence it. [^R0062]
- Anisotropy mainly results from preferred grain orientation caused by mechanical forming. [^R0325]
- Modern sheet materials are designed to keep anisotropy approximately constant during processing; AA6016-T4 shows mild anisotropy that changes little during mechanical tests. [^R0407]
- Anisotropy in extruded bars: longitudinal extrusion of Al6061-T6 produced circumferential symmetry but strong yield anisotropy along axial versus radial directions. [^R0040]

### Characterisation
- Sheet metals exhibit orthotropy (symmetry with respect to three orthogonal planes) from the rolling process. [^R0407]
- Plastic anisotropy is assessed through the variation of uniaxial yield stress and the Lankford coefficient with direction relative to the rolling direction, measured at 0, 45 and 90 degrees, plus the equi-biaxial yield stress. [^R0407][^R0035][^R0042]
- Yield surfaces of sheet metals are not symmetric in the biaxial region, a consequence of plastic anisotropy. [^R0407]
- Testing methods exist for evaluating plastic anisotropy of round bars, wire and tubes. [^R0044]
- The Lankford r-value is the ratio of width to thickness plastic strain in uniaxial tension; r = 1 for isotropic sheet and r > 1 for anisotropic sheet. [^R0327][^R0332][^R0325]
- Measured r-values of sheet are seldom identical in all directions, so an average r is used as a practical approximation of normal anisotropy. [^R0555]
- The biaxial coefficient of plastic anisotropy was measured by thickness compression tests (rbx = 1.037 for AA6016-T4). [^R0407]

### Typical values
- Rimmed and semikilled steels have average r near 1.0-1.3; aluminum-killed steels with strong {111} texture reach 1.5-1.8; Ti- or Nb-stabilized steels approach or exceed 2.0. [^R0327]
- AA5042-H2 has r0 = 0.354, r45 = 1.069 and r90 = 1.396. [^R0389]
- For 2024-O aluminium the thickness anisotropy indices were r0 = 0.56, r45 = 0.76 and r90 = 0.65. [^R0354]
- AA3103-0 1.2 mm sheet: uniaxial yield stress rose from 55 MPa at 0 degrees to 61 MPa at 75 and 90 degrees, and r fell from 0.639 at 0 degrees to 0.513 at 45 degrees. [^R0041]
- Measured r-values were about 1.5 for A-K steel, 0.9 for brass and 0.6 for aluminum. [^R0456]
- Soft aluminum, brass and copper were nearly planar isotropic (R about 0.8 to 1.0), while the steel had an average R of about 1.5. [^R0332]
- The NUMISHEET front fender steel had average normal anisotropy r of 1.71 and Hill 1979 parameter M of 2.0. [^R0578]
- In H24 AZ31B magnesium sheet at room temperature, transverse direction samples showed r about 3 while rolling direction samples were nearly isotropic with r about 1; annealing to O temper reduced flow stress anisotropy but increased normal anisotropy, with r about 2 for RD and 4 for TD. [^R0409]
- TD samples were stronger than RD samples at every temperature tested, linked to the oblique basal texture tilted toward RD. [^R0409]
- In MB2 extruded bar the radial yield stress was about 25 percent lower than the longitudinal yield stress (about 270 MPa versus 340 MPa). [^R0040]

### Effects on forming
- Normal anisotropy, expressed by the average r-value, increases maximum drawability and should be as high as possible. [^R0407][^R0327]
- Planar anisotropy, expressed by delta r, produces earing after deep drawing and should be as low as possible. [^R0407][^R0327][^R0412]
- A combination of high average r and low delta r gives optimum drawability. [^R0327]
- Strong in-plane variations of r-value can cause earing in deep drawn parts. [^R0409]
- Higher r resists thinning, but low R below 1 is suggested to suppress localized necking when the stress ratio is low, while high R is preferred in strict punch stretching. [^R0332][^R0325]
- Anisotropy has a larger influence on void growth rate than void shape, since the factor 3/h dominates. [^R0050]
- In metal forming, anisotropic ductility can be significant; with 1% particles and lambda0 = 2 ductility may change by more than a factor of 2 between orthogonal directions. [^R0050]
- A smaller r favours plane-strain conditions in the unsupported region. [^R0578]
- A lower plastic anisotropy parameter r was calculated to raise the FLD near balanced biaxial tension, though fracture may mask this effect. [^R0456]
- Lower normal anisotropy increases flange thickening and the bending energy needed. [^R0389]
- Anisotropy evolution with plastic work affects cup height distribution but not the number of ears predicted by CPB06ex2. [^R0389]
- Strong anisotropy of aluminium sheet is cited as a reason for missing wrinkles in the rolling direction region. [^R0389]
- A higher Lankford value makes the outer diameter decrease more during tensile deformation, expected to reduce outer diameter from the die approach end during hollow sinking. [^R0550]
- Plastic anisotropy severely affects the formability of automotive body sheet. [^R0062]
- Earing is a wavy edge on a deep drawn cup controlled by planar anisotropy; ear height correlates with the angular variation of R. [^R0412][^R0325]

### Springback and yield criteria
- Yield functions must describe the yield locus quantitatively for simulation. [^R0041][^R0035][^R0042]
- Choosing an anisotropic yield function does not guarantee improved springback prediction: Hill 48 gave a poorer fit than von Mises, while Barlat YLD 96 matched yield stress and r-value variation well. [^R0068]
- Accounting for the Bauschinger effect improves springback prediction for all yield functions. [^R0068]
- Anisotropy in an aluminium sheet affects springback prediction, with the yield function choice strongly affecting it. [^R0068]
- For an isotropic matrix all Hill coefficients equal 1, giving h = 2 and recovering Gurson's flow potential. [^R0050]
- Hill anisotropy coefficients in a numerical example were M11 = 0.733, M22 = 0.57, M33 = 0.499, M44 = 3.669, M55 = 1.141 and M66 = 2.2. [^R0039]
- In an anisotropic matrix the microscopic equivalent strain rate depends on azimuthal angle, so averaging over confocal spheroids must include that dependence. [^R0039]
- Plastic anisotropy during load-up was predicted well, with the {200} family showing the largest deviation from ideal elastic behaviour. [^R0013]
- Magnesium extruded rods and rolled plates show strong anisotropy and tension-compression asymmetry that can be reproduced by mapping textures into finite element models. [^R0131]
- Yield surfaces are asymmetric in the biaxial region. [^R0407]

# Equations
- Hill equivalent stress: $\sigma_H = \left(\frac{3}{2}\left(h_1 s_{11}^2 + h_2 s_{22}^2 + h_3 s_{33}^2 + 2h_4 s_{23}^2 + 2h_5 s_{31}^2 + 2h_6 s_{12}^2\right)\right)^{1/2}$ where $h_i$ are anisotropy coefficients and $s_{ij}$ are stress deviator components [^R0050]
- Average plastic strain ratio: $\bar{R} = \frac{R_0 + R_{90} + 2R_{45}}{4}$ where $R_0$, $R_{45}$, $R_{90}$ are values at 0, 45 and 90 degrees to rolling direction [^R0325]
- Planar anisotropy: $\Delta R = \frac{R_0 + R_{90} - 2R_{45}}{2}$ [^R0325]
- Plastic strain ratio: $r = \varepsilon_w/\varepsilon_t$ where $\varepsilon_w$ is true width strain and $\varepsilon_t$ is true thickness strain [^R0327]
- Average normal anisotropy: $r_m = \frac{r_0 + 2r_{45} + r_{90}}{4}$ [^R0327]
- Planar anisotropy: $\Delta r = \frac{r_0 + r_{90} - 2r_{45}}{2}$; positive gives earing at 0 and 90 degrees, negative at 45 degrees, zero means no earing [^R0327]

# Practical guidance
- Keep average r high and planar anisotropy Delta r low to improve drawability and reduce earing. [^R0327][^R0407]
- Use an anisotropic yield description with measured yield stresses and r-values at 0, 45 and 90 degrees and an equi-biaxial value for forming simulation. [^R0035][^R0042]
- Do not assume a yield function improves springback by itself; verify its fit to yield stress and r-value variation and include the Bauschinger effect. [^R0068]
- Control planar anisotropy in the rolling plane through production scheduling because it causes earing and wasted material. [^R0327]

# Related concepts

- [lankford coefficient](/plasticity/lankford-coefficient.md)
- [r-value](/plasticity/r-value.md)
- [earing](/quality_defects/earing.md)
- [yield criterion](/plasticity/yield-criterion.md)
- [crystallographic texture](/hardening_microstructure/crystallographic-texture.md)
- [yield locus](/plasticity/yield-locus.md)
- [texture](/hardening_microstructure/texture.md)
- [deep drawing](/process_design_simulation/deep-drawing.md)
- [anisotropic yield criterion](/plasticity/anisotropic-yield-criterion.md)
- [lankford parameter](/plasticity/lankford-parameter.md)
- [normal anisotropy](/plasticity/normal-anisotropy.md)
- [forming limit diagram](/formability_failure/forming-limit-diagram.md)

[^R0013]: Microstructure-informed, predictive crystal plasticity finite element model of fatigue-dwells (2020), p. 27
[^R0032]: Yield criteria for anisotropic elasto-plastic metals (1995), p. 5, 9
[^R0035]: An anisotropic yield criterion for sheet metals (2004), p. 1, 2
[^R0039]: Approximate yield criteria for anisotropic metals with prolate or oblate voids (2006), p. 5, 9
[^R0040]: Parameter Estimation and Application of Anisotropic Yield Criteria for Cylindrical Aluminum Extrusions: Theoretical Developments and Stereo DIC Measurements (2021), p. 5, 11, 12, 13
[^R0041]: Recent Anisotropic Yield Criteria for Sheet Metals (2002), p. 1, 3, 7
[^R0042]: A New Yield Criterion for Orthotropic Sheet Metals under Plane-Stress Conditions (2000), p. 1, 4
[^R0044]: Formability of Metallic Materials: Plastic Anisotropy, Formability Testing, Forming Limits (front matter) (2000), p. 6, 7, 86
[^R0050]: Failure of Metals I: Brittle and Ductile Fracture (2016), p. 51, 52, 57, 66
[^R0062]: A numerical study of the influence of crystal plasticity modeling parameters on the plastic anisotropy of rolled aluminum sheet (2020), p. 1, 2
[^R0063]: Another perspective on elastic and plastic anisotropy of textured metals (2021), p. 1, 10
[^R0064]: Deformation and Fracture Lab Course: Anisotropic and heterogeneous behaviour during plastic deformation (2013), p. 1
[^R0068]: Springback (2006), p. 17
[^R0131]: Micromechanical Modeling of the Deformation of HCP Metals (2008), p. 93
[^R0136]: The theory of plane plastic strain for anisotropic metals (1949), p. 2
[^R0325]: Metal forming processes (lecture slides) (), p. 78, 79, 80
[^R0327]: Mechanical Metallurgy of Flat-Rolled Metal Products (Chapter 1) in Handbook of Metalforming Processes (1999), p. 47, 48
[^R0332]: Plastic Instability and Fracture in Sheets Stretched over Rigid Punches (1961), p. 13, 14, 24, 26, 58
[^R0354]: Research on Springback Simulation in Rubber Diaphragm Forming of Aircraft U-Shaped Parts Based on Autoform (2025), p. 5, 6
[^R0389]: Analysis of Wrinkling in Deep Drawing Processes (2019), p. 6, 11, 43, 69
[^R0407]: Multiscale Modelling in Sheet Metal Forming (ed. D. Banabic) (2016), p. 7, 13, 14, 17, 68, 69, 113, 114
[^R0409]: Plastic anisotropy and the role of non-basal slip in magnesium alloy AZ31B (2005), p. 4, 5, 11, 13, 23
[^R0412]: Mechanics of Sheet Metal Forming (NPTEL course playlist, NOC) (2024), p. 275, 276
[^R0456]: Drawbead Forces in Sheet Metal Forming (1978), p. 295, 297
[^R0550]: Tube and Sheet Metal Forming Processes and Applications (ed. G. Centeno) (2022), p. 170
[^R0555]: Chapter 1: mathematical background - in Metal Forming Analysis (R.H. Wagoner, J.-L. Chenot) (2001), p. 12
[^R0578]: Chapter 11: sheetforming analysis - in Metal Forming Analysis (R.H. Wagoner, J.-L. Chenot) (2001), p. 43, 51
