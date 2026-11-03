---
type: Model
title: forming limit curve
description: A curve in major-minor strain space marking the strain combinations at which sheet metal begins to neck locally or fracture, used to judge formability.
tags:
- forming limit curve
- sheet metal
- necking
- formability
- strain path
- FLD
sources:
- id: R0034
  resource: /references/R0034.md
  title: Influences of Yield Criteria on Stress Based Forming Limit Diagram of DP980 Steel
- id: R0044
  resource: /references/R0044.md
  title: 'Formability of Metallic Materials: Plastic Anisotropy, Formability Testing, Forming Limits (front matter)'
- id: R0052
  resource: /references/R0052.md
  title: 'Unsupervised Deep Learning for Advanced Forming Limit Analysis in Sheet Metal: A Tensile Test-Based Approach'
- id: R0055
  resource: /references/R0055.md
  title: Advanced Failure Prediction Methods in Sheet Metal Forming - 5th Forming Technology Forum Zurich 2012 Proceedings
- id: R0059
  resource: /references/R0059.md
  title: Prediction of forming limit diagrams for steel sheets with an artificial neural network and comparison with empirical and theoretical models
- id: R0093
  resource: /references/R0093.md
  title: Springback compensation of symmetrical and quasi-symmetrical sheet metal car body parts
- id: R0120
  resource: /references/R0120.md
  title: A sheet metal necking formability diagram for nonlinear strain paths
- id: R0127
  resource: /references/R0127.md
  title: Novel Instability Framework to Predict Local Formability in 3rd Gen AHSS B-Pillar Technology Demonstrator
- id: R0293
  resource: /references/R0293.md
  title: Determination of Forming Limit Curves - Strain Path and Failure Analysis
- id: R0298
  resource: /references/R0298.md
  title: Comparison of nonlinear strain path correction models for the FLD characterization
- id: R0353
  resource: /references/R0353.md
  title: Simulation of metal forming - Visualization of invisible phenomena in the digital era
- id: R0359
  resource: /references/R0359.md
  title: 'Optimizing Formability in the Production of 304 Stainless Steel Parts: A Comprehensive Study Using SIMULIA ABAQUS and Taguchi Method'
- id: R0407
  resource: /references/R0407.md
  title: Multiscale Modelling in Sheet Metal Forming (ed. D. Banabic)
- id: R0412
  resource: /references/R0412.md
  title: Mechanics of Sheet Metal Forming (NPTEL course playlist, NOC)
- id: R0431
  resource: /references/R0431.md
  title: A review on hot stamping
- id: R0435
  resource: /references/R0435.md
  title: 'Investigation of deformation and failure features in hot stamping of AA6082: Experimentation and modelling'
- id: R0448
  resource: /references/R0448.md
  title: Global vs Local Formability (AHSS Application Guidelines)
- id: R0450
  resource: /references/R0450.md
  title: Experimental studies of necking and fracture limits of boron steel sheet under hot stamping conditions
- id: R0455
  resource: /references/R0455.md
  title: Friction and Lubrication in Sheet Metal Forming
- id: R0456
  resource: /references/R0456.md
  title: Drawbead Forces in Sheet Metal Forming
- id: R0486
  resource: /references/R0486.md
  title: 'Aluminium Automotive Manual - Manufacturing: 3 Forming'
- id: R0502
  resource: /references/R0502.md
  title: 'Thermo-mechanical sheet metal forming of aero engine components in Ti-6Al-4V, Part 1: Material characterisation'
- id: R0503
  resource: /references/R0503.md
  title: Time Dependent FLC Determination — Comparison of Different Algorithms to Detect the Onset of Unstable Necking before Fracture
- id: R0507
  resource: /references/R0507.md
  title: Comparative Investigation of the Experimental Determination of AA5086 FLCs under Different Necking Criteria
- id: R0508
  resource: /references/R0508.md
  title: Characterization and Prediction of Plane Strain Bendability in Advanced High-Strength Steels
- id: R0550
  resource: /references/R0550.md
  title: Tube and Sheet Metal Forming Processes and Applications (ed. G. Centeno)
- id: R0562
  resource: /references/R0562.md
  title: 5 Load instability and tearing - in Mechanics of Sheet Metal Forming, 2nd ed. (Z. Marciniak, J.L. Duncan, S.J. Hu)
- id: R0572
  resource: /references/R0572.md
  title: Index - in Mechanics of Sheet Metal Forming, 2nd ed. (Z. Marciniak, J.L. Duncan, S.J. Hu)
- id: R0576
  resource: /references/R0576.md
  title: Solutions to exercises - in Mechanics of Sheet Metal Forming, 2nd ed. (Z. Marciniak, J.L. Duncan, S.J. Hu)
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
The forming limit curve (FLC) is a curve in major-minor strain space giving the limit strain combinations at which localized necking begins in sheet metal, spanning uniaxial tension through plane strain to biaxial stretching. Strains below the curve are safe, while strains reaching it indicate onset of necking and strains above it lead to failure. It is the boundary of a forming limit diagram (FLD).

# Key facts

### Definition and interpretation
- The FLC plots major strain against minor strain and spans from uniaxial tension through plane strain to biaxial stretching [^R0293]
- The curve separates the fail region (above) from the safe region (below) on a forming limit diagram [^R0407]
- The curve corresponds to the onset of localised necking in each strain state [^R0055]
- Strains below the curve are safe; strains reaching it indicate onset of necking; strains above it lead to failure [^R0412]
- The FLC is a material property; heat treatment or processing such as friction stir welding can change it, while other changes leave it unchanged [^R0412]
- Limit strains are a material property and do not change unless the material changes [^R0412]
- A transition band can be defined between a safe lower line and the FLC, warning that strains entering it may reach the limit [^R0412]
- The FLC is a surface specific to local boundary conditions rather than a single curve [^R0127]

### Experimental determination
- According to ISO 12004-2, FLCs are determined experimentally by Nakajima or Marciniak tests [^R0293]
- The onset of necking defining FLC points is determined by fitting an inverse parabola to strain values on section lines [^R0293]
- The maximum strain value measured before failure is taken as the failure limit; the failure point is the maximum strain one frame before failure [^R0293]
- The standardized FLC represents the onset of necking; the maximum strain at failure is reported separately and the two can differ [^R0293]
- Experimental determination per ISO 12004-2 is time-consuming and expensive, and FLCs vary even within one steel grade [^R0055]
- Experimental determination takes the FLC from the last image before fracture [^R0055]
- The FLC can be obtained by measuring strains from deformed circle grids near the neck over various strain ratios, or predicted theoretically with an assumed initial inhomogeneity factor [^R0412]
- Circle grids or digital image correlation measure strains at fracture in Marciniak or Nakazima tests [^R0120]
- Experimental FLCs are often obtained by fitting a curve to limit strain points from several strain paths [^R0507]
- The curve is constructed by fitting two straight lines to left and right data points and connecting them at their intersection [^R0059]
- Limit strains read from the curve depend significantly on the necking criterion used; in AA5086 Marciniak tests different criteria gave clearly different curves [^R0507]
- Time dependent methods generally shift the curve to greater strains than the ISO 12004-2 section method, mainly in plane strain and biaxial regions [^R0503]
- The ISO 12004-2 section method often describes lower maximum formability than strains reached in production parts [^R0503]

### Theoretical prediction
- Theoretical curves from different models vary in agreement with experiments, but sufficient accuracy is achievable in theoretical computation [^R0055]
- FLCs depend on the yield loci and hardening functions, so accurate prediction requires a well-established yield locus model [^R0055]
- Anisotropic sheet can show direction dependence; the effect is not remarkable for weakly anisotropic material but is significant for strongly anisotropic sheet [^R0055]
- The left branch (rho between -1 and 0) and right branch (0 to 1) are computed with different equilibrium and compatibility constraints [^R0407]
- Hill (1952) bifurcation covered only the left side of the FLD; Stören and Rice (1975) extended it to the right side [^R0407]
- On the right branch, Hora's MMFC underestimates formability while M-K and EMFC match experiments better [^R0407]
- The intersection with the zero-minor-strain axis (FLD0) depends mainly on the strain hardening coefficient and sheet thickness [^R0407]
- The curve intersects the major strain axis at approximately the strain-hardening index n for small initial inhomogeneity [^R0562]
- Localization-band bifurcation with deformation theory predicts biaxial limits without an imperfection; the curve falls slightly or stays flat for N near 0.50, unlike flow theory which rises steeply [^R0456]
- Experiments on isotropic metals with N below 0.25 show limit strain rising from plane strain to equibiaxial, less steeply than flow theory predicts and closer to deformation theory [^R0456]
- Limit strain outside the neck is significantly lower than in-neck strain at loss of stability for inhomogeneous material, most sensitive as homogeneity approaches one [^R0456][^R0455]
- Forming limit curves are difficult to derive for hydroforming feedstock; necking is not the only failure mode there [^R0486]

### Strain path and conditions
- The Nakajima FLC assumes linear strain paths, which is only partially valid in practice; measured limits are affected by strain path nonlinearity [^R0293]
- Friction, biaxial prestress and bending superposition cause deviations from the linear strain path assumed by the standard [^R0052]
- The curve depends on the applied loading path, unlike fracture forming limits [^R0550]
- The curve depends on forming conditions as well as sheet properties, because operations differ in stabilizing and destabilizing factors [^R0456][^R0455]
- Prestraining in uniaxial tension followed by equibiaxial stretching gives the highest subsequent limits; uniaxial prestrain followed by plane strain gives limits below the simple-path curve [^R0456][^R0455]
- The curve must be redetermined after a first deformation, since each prior path gives a different curve [^R0120]
- Deformation history influences the forming limit as reported in the literature [^R0293]
- Friction conditions can shift the measured curve left or right [^R0059]
- Punch diameter and geometry, friction, marker size and measurement resolution can shift the curve up or down, so a band is more practical than a single curve [^R0059]
- A single curve cannot exactly describe the forming limit because material properties vary between batches, motivating the forming limit band concept [^R0407]
- The forming limit band covers the entire dispersion of curves for a material [^R0407]
- Temperature, increasing martensite volume fraction and strain rate are not described by FLC-based analysis [^R0055]
- At elevated temperatures formability depends on strain, temperature, strain rate and microstructure; hot FLCs are measured with heated Nakajima or Marciniak tests [^R0431]
- Higher initial blank temperature or sheet thickness gives higher critical strain in plane strain [^R0431]
- For boron steel 22MnB5 at 750-850 °C and 0.02-0.5 /s, limit major strains varied by less than 12% [^R0450]
- AA6082 shows higher ductility at higher strain rate, opposite to most materials [^R0435]

### Limitations
- The curve is restricted to linear strain paths, mostly met only in the first deep-drawing step [^R0055]
- The curve does not clearly distinguish localized necking from later crack nucleation, so hemming edge and surface cracks cannot be accurately predicted [^R0055]
- Localization occurs significantly earlier than actual rupture; rupture occurs at a higher critical strain [^R0055]
- The conventional curve does not capture fracture before necking, so it cannot predict fractures in tight bends or cut-edge stretching [^R0448]
- Standard evaluation works well for materials with a pronounced necking zone but shows weaknesses for materials without a defined necking phase, such as high-strength steels [^R0293]
- Traditional determination treats necking as a discrete event, whereas statistical analysis shows necking is a gradual transition [^R0055]
- The curve lies about 0.07 to 0.12 in major strain below the fracture limit curve measured with 6.4 mm scribed circles for sheet K1; the band between them represents states that cannot be pressed successfully [^R0456][^R0455]
- The in-plane curve is limited for assessing part feasibility in regions with bending and tool contact; Marciniak-type predictions are too conservative there [^R0127]
- Commercial finite element codes still use experimental or semi-empirical FLDs because models cannot predict limit strains accurately for all materials, thicknesses, rates, temperatures and strain paths [^R0407]
- The curve is not universally defined in shape for the fracture limit curve [^R0448]

### Other
- Keeler and Goodwin originally proposed the curve and it is the most widely accepted tool for assessing sheet formability [^R0052][^R0450]
- A regression model using sheet thickness and tensile data predicted FLCs for 332 cases with about 11% average relative deviation [^R0055]
- Tensile, notched tensile and hydraulic bulge specimens give a more linear strain path than standard Nakajima tests [^R0293]
- In practice a safety margin of about 40% on measured limits is assumed to avoid strain localisation [^R0502]
- Cracks predicted in a drawshell were identified using the curve for failure prediction [^R0093]

# Equations
- $\varepsilon_1^* = \frac{N}{1+\rho}$, where $\varepsilon_1^*$ is Hill's critical localization strain in the major direction, $\rho = \varepsilon_2/\varepsilon_1$ is the strain ratio, and $N$ is the strain hardening exponent; valid for $\rho \le 0$ from rigid-plastic flow theory [^R0456]

# Practical guidance
- Designers check that no location in a component strain path crosses the curve; crossing indicates failure and calls for changing material or process conditions such as lubrication, temperature or strain rate [^R0412]
- Process design should keep strains well below the curve [^R0562]
- Adopting the in-plane curve for part feasibility may lead to an overly conservative product design [^R0127]
- The curve can be used to diagnose sheet grades and select materials and process conditions such as lubrication, temperature and strain rate [^R0412]
- Physically based alloy-specific material models calibrated by experiments can be used with commercial FE software to determine curves, avoiding many costly tests [^R0435]

# Related concepts

- [necking](/formability_failure/necking.md)
- [nakajima test](/testing_characterisation/nakazima-test.md)
- [strain path](/formability_failure/strain-path.md)
- [forming limit diagram](/formability_failure/forming-limit-diagram.md)
- [plane strain](/plasticity/plane-strain.md)
- [limit strain](/formability_failure/limit-strain.md)
- [marciniak test](/testing_characterisation/marciniak-test.md)
- [strain localization](/formability_failure/strain-localization.md)
- [strain hardening](/hardening_microstructure/strain-hardening.md)
- [localized necking](/formability_failure/localized-necking.md)
- [fracture limit curve](/formability_failure/fracture-limit-curve.md)
- [forming limit stress diagram](/formability_failure/forming-limit-stress-diagram.md)

[^R0052]: Unsupervised Deep Learning for Advanced Forming Limit Analysis in Sheet Metal: A Tensile Test-Based Approach (2023), p. 1, 2
[^R0055]: Advanced Failure Prediction Methods in Sheet Metal Forming - 5th Forming Technology Forum Zurich 2012 Proceedings (2012), p. 5, 8, 62, 63, 64, 65, 68, 69, 70, 72, 145, 147, 148, 150
[^R0059]: Prediction of forming limit diagrams for steel sheets with an artificial neural network and comparison with empirical and theoretical models (2024), p. 17, 21
[^R0093]: Springback compensation of symmetrical and quasi-symmetrical sheet metal car body parts (2025), p. 5
[^R0120]: A sheet metal necking formability diagram for nonlinear strain paths (2019), p. 4
[^R0127]: Novel Instability Framework to Predict Local Formability in 3rd Gen AHSS B-Pillar Technology Demonstrator (2022), p. 2, 3, 10, 22
[^R0293]: Determination of Forming Limit Curves - Strain Path and Failure Analysis (2022), p. 1, 2, 3, 4, 5, 6, 7
[^R0407]: Multiscale Modelling in Sheet Metal Forming (ed. D. Banabic) (2016), p. 220, 222, 223, 249, 250, 257, 258, 259, 262, 271, 284, 295, 296
[^R0412]: Mechanics of Sheet Metal Forming (NPTEL course playlist, NOC) (2024), p. 133, 141, 142, 143, 144
[^R0431]: A review on hot stamping (2010), p. 8, 9
[^R0435]: Investigation of deformation and failure features in hot stamping of AA6082: Experimentation and modelling (2012), p. 12
[^R0448]: Global vs Local Formability (AHSS Application Guidelines) (2021), p. 2, 3, 4
[^R0450]: Experimental studies of necking and fracture limits of boron steel sheet under hot stamping conditions (2022), p. 2, 22, 28
[^R0455]: Friction and Lubrication in Sheet Metal Forming (1978), p. 225, 229, 319, 322, 326
[^R0456]: Drawbead Forces in Sheet Metal Forming (1978), p. 141, 143, 154, 155, 225, 229, 231, 322, 323, 324, 326
[^R0486]: Aluminium Automotive Manual - Manufacturing: 3 Forming (2002), p. 84, 85
[^R0502]: Thermo-mechanical sheet metal forming of aero engine components in Ti-6Al-4V, Part 1: Material characterisation (2013), p. 6, 9, 11
[^R0503]: Time Dependent FLC Determination — Comparison of Different Algorithms to Detect the Onset of Unstable Necking before Fracture (2013), p. 1, 2, 5, 6
[^R0507]: Comparative Investigation of the Experimental Determination of AA5086 FLCs under Different Necking Criteria (2021), p. 8, 10, 11
[^R0550]: Tube and Sheet Metal Forming Processes and Applications (ed. G. Centeno) (2022), p. 35, 36
[^R0562]: 5 Load instability and tearing - in Mechanics of Sheet Metal Forming, 2nd ed. (Z. Marciniak, J.L. Duncan, S.J. Hu) (2002), p. 14, 15, 17, 18, 19
