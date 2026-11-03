---
type: Defect
title: ductile fracture
description: Ductile fracture is metal failure after substantial plastic strain, driven by nucleation, growth and coalescence of voids or by plastic instability, and it limits formability.
tags:
- ductile fracture
- void coalescence
- stress triaxiality
- formability
- fractography
- sheet metal
sources:
- id: R0017
  resource: /references/R0017.md
  title: Microstructural Modelling of Dual-Phase Steels through Polycrystalline Plasticity at RVE Level
- id: R0039
  resource: /references/R0039.md
  title: Approximate yield criteria for anisotropic metals with prolate or oblate voids
- id: R0050
  resource: /references/R0050.md
  title: 'Failure of Metals I: Brittle and Ductile Fracture'
- id: R0054
  resource: /references/R0054.md
  title: Failure analysis based on microvoid growth for sheet metal during uniaxial and biaxial tensile tests
- id: R0055
  resource: /references/R0055.md
  title: Advanced Failure Prediction Methods in Sheet Metal Forming - 5th Forming Technology Forum Zurich 2012 Proceedings
- id: R0058
  resource: /references/R0058.md
  title: Numerical analysis of failure in sheet metal forming with experimental validation
- id: R0332
  resource: /references/R0332.md
  title: Plastic Instability and Fracture in Sheets Stretched over Rigid Punches
- id: R0339
  resource: /references/R0339.md
  title: The Effect of Degree of Saturation of Terminal Solid Solutions on Susceptibility to Plastic Instability in Pure Shear
- id: R0340
  resource: /references/R0340.md
  title: Plasticity and Deformation Mechanisms of Ultrafine-Grained Ti in Necking Region Revealed by Digital Image Correlation Technique
- id: R0374
  resource: /references/R0374.md
  title: High strain rate properties of metals and alloys
- id: R0407
  resource: /references/R0407.md
  title: Multiscale Modelling in Sheet Metal Forming (ed. D. Banabic)
- id: R0435
  resource: /references/R0435.md
  title: 'Investigation of deformation and failure features in hot stamping of AA6082: Experimentation and modelling'
- id: R0443
  resource: /references/R0443.md
  title: Formability and Damage in Electromagnetically Formed AA5754 and AA6111
- id: R0446
  resource: /references/R0446.md
  title: Microstructures, Forming Limit and Failure Analyses of Inconel 718 Sheets for Fabrication of Aerospace Components
- id: R0497
  resource: /references/R0497.md
  title: 'Single point incremental forming: An assessment of the progress and technology trends from 2005 to 2015'
- id: R0562
  resource: /references/R0562.md
  title: 5 Load instability and tearing - in Mechanics of Sheet Metal Forming, 2nd ed. (Z. Marciniak, J.L. Duncan, S.J. Hu)
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Ductile fracture is failure of metals after large or substantial plastic deformation, occurring by nucleation, growth and coalescence of microvoids or by mechanical (plastic) instability often involving shear bands. Void nucleation typically starts at second phase particles or inclusions. It is one of the micromechanisms that limit formability in sheet metal.[^R0050][^R0407][^R0435][^R0055]

# Key facts

### Mechanisms
- Ductile fracture in metals is governed by cavity growth and coalescence, often initiated from second phase particles.[^R0050]
- Ductile fracture occurs by void nucleation at inclusions, growth aided by plasticity, and coalescence, or by mechanical instability usually involving shear bands.[^R0050]
- Ductile fracture always involves void or microcrack coalescence at some level, but failure may be controlled by coalescence (notched or precracked specimens, round smooth bars) or by macroscopic plastic instability.[^R0050]
- Voids nucleate at inclusions or grain boundaries and grow where triaxial stresses are large; larger voids promote bands of localized deformation where new small voids nucleate, which link up to form a macroscopic crack.[^R0407]
- Localized necking followed by void coalescence within the neck gives a cup-and-cone fracture.[^R0407]
- Non-metallic inclusions and second phase particles act as void sources when they fracture or decohere from the matrix; the most common mode is interfacial decohesion.[^R0435]
- In AA6082 hot deformation, voids nucleate by debonding at particle/matrix interfaces at grain boundaries, and grow quickly once debonding is complete.[^R0435]
- Fracture in ductile materials often results from intense strain localisation on planes of maximum shear.[^R0562]
- Failure of high strength steels and aluminium alloys is likely governed by linkup of crack-like voids, a mechanism poorly captured by state-of-the-art computational micromechanics.[^R0050]
- For DP980 dual phase steel, voids link up along the direction of maximum shear stress for central hole, in-plane shear and notched specimens with stress triaxiality from 0 to 0.6.[^R0055]
- Void shape controls ductile fracture at low stress triaxiality in shear: voids are oblate at low triaxiality and approximated as prolate ellipsoids at intermediate triaxiality.[^R0055]
- Voids typically nucleate around particles with different deformation behaviour than the matrix; higher hydrostatic stress and higher stress perpendicular to the fiber promote ductile fracture.[^R0332]

### Role in sheet forming
- Sheet metals usually fail mainly by necking, while voids mainly provide the final fracture mechanism in the necking region, especially under biaxial strain.[^R0407]
- Failure in metal forming is mainly due to the development of ductile damage; necking is often followed almost immediately by cracking in high-strength, limited-formability sheets such as titanium or aluminium alloys.[^R0058]
- Ductile fracture with little necking occurs in AHSS sheet forming at the tool radius and in hemming, where thickness reduction is negligible and necking-based models cannot predict failure.[^R0055]
- Ductile fracture cannot be modelled with localized necking criteria; it requires dedicated fracture criteria, and it occurs in strain states distinct from necking, including edge cracks from prior cutting and bending edge rupture.[^R0055]
- Shear fracture may occur in the tension-compression region of the forming limit diagram; it has been observed for aluminium and AHSS with considerable blank thickness but not clearly for thin automotive steel blanks.[^R0055]
- In less ductile materials the neck may fracture before plane strain is reached, reducing the limit strains.[^R0562]
- Micrographs of EMF materials indicate they do not fail in pure ductile fracture but in a combination of plastic collapse, ductile fracture and shear band fracture.[^R0443]

### Influencing factors
- In general, the higher the stress triaxiality, the lower the fracture strain.[^R0050]
- The plastic strain at fracture depends on stress triaxiality; it is maximum under axisymmetric loading and minimum under plane strain.[^R0055]
- In ductile metals the fracture strain in simple tension generally increases with temperature, while in some steels it shows a ductility-minimum point.[^R0050]
- Fracture strain decreases with increasing strain rate in Mg alloys, while in some Al alloys it increases with strain rate.[^R0050]
- Grain size has an important influence on the true ductile fracture stress and consequent true fracture strain of metals.[^R0374]
- Fracture stress and strain are lower perpendicular to the rolling (fiber) direction.[^R0332]
- Failure instability in tension occurs at an angle less than 45 degrees to the loading axis, often as pairs of bands, and fracture follows almost instantly.[^R0339]
- No measure of ductile fracture resistance is intrinsic to the material; nominal strain, stress or energy measures are used.[^R0050]

### Fractography
- Dimples elongated in the shear direction near a shear zone indicate ductile fracture with a shear mechanism.[^R0054]
- Larger dimples, often containing second phase particles, and larger average void sizes indicate a dominant ductile fracture mechanism.[^R0054]
- Dimples are initiation sites for fracture and their spacing determines dimple size.[^R0340]
- Elongated dimples with spherical carbide particles indicate decohesion of hard-phase particles from the matrix, while equiaxed dimples without nearby particles indicate large plastic deformation before ductile rupture of the matrix.[^R0446]
- Fracture was identified with the onset of a local shear trough on the surface, which coincided with an arrest in the punch load record.[^R0332]

### Modelling
- Fracture loci are commonly represented in the space of equivalent strain and stress triaxiality.[^R0017]
- Phenomenological ductile fracture models are compared with combined GTN and MK approaches for predicting forming limits of high-strength aluminium alloys such as AA2024-T3.[^R0407]
- Yield criteria for voided anisotropic sheet can be used to predict forming limits of sheets containing voids.[^R0039]
- A modified Gurson-Tvergaard-Needleman model predicted fracture depth of 31.68 mm against 30.29 mm measured for a hyperbolic cone of grade 1 titanium, an error below 5 percent.[^R0497]
- Fracture in SPIF is governed by damage from local bending and shear and can be modelled with a Gurson-type model.[^R0017]
- Failure of dual-phase steel sheets in stretch-bending tests can be predicted with phenomenological fracture models.[^R0017]
- Failure in sheet forming can be predicted by criteria for ductile and shear fracture covering different fracture modes.[^R0407]
- Ductile fracture and cleavage are treated separately, and a universal theory of ductile fracture is still lacking.[^R0050]

### Disagreements and notes
- Notes disagree on whether ductile fracture is always the dominant mode: some sources describe sheet failure as predominantly ductile damage, while others report that EMF failures are not purely ductile.[^R0058][^R0443]
- Type A tensile fracture (perpendicular on wide face, 45-65 degrees on edge) occurred in both coarse and fine grained alloys; Type B occurred only in coarse grained alloys.[^R0339]
- Coarse grained Ti showed a fracture surface area reduction of 50% with large elongated dimples, while UFG Ti showed 41% with smaller dimples.[^R0340]

# Equations
- Stress triaxiality: $\eta=\frac{\sigma_m}{\bar{\sigma}}$, where $\eta$ is stress triaxiality, $\sigma_m$ is the mean (hydrostatic) stress and $\bar{\sigma}$ is the equivalent stress.[^R0055]

# Practical guidance
- Use dedicated ductile fracture criteria rather than localized necking criteria when predicting failure with little necking, such as at tool radii, in hemming, or at cut or bent edges.[^R0055]
- Consider stress triaxiality and void shape when assessing ductile fracture at low triaxiality in shear.[^R0055]

# Related concepts

- [stress triaxiality](/formability_failure/stress-triaxiality.md)
- [void coalescence](/formability_failure/void-coalescence.md)
- [forming limit diagram](/formability_failure/forming-limit-diagram.md)
- [gurson model](/formability_failure/gurson-model.md)
- [fracture locus](/formability_failure/fracture-locus.md)
- [void growth](/formability_failure/void-growth.md)
- [void nucleation](/formability_failure/void-nucleation.md)
- [gurson tvergaard needleman model](/formability_failure/gurson-tvergaard-needleman-model.md)
- [void nucleation and growth](/formability_failure/void-nucleation-and-growth.md)
- [shear band](/formability_failure/shear-band.md)
- [plastic instability](/formability_failure/plastic-instability.md)
- [necking](/formability_failure/necking.md)

[^R0017]: Microstructural Modelling of Dual-Phase Steels through Polycrystalline Plasticity at RVE Level (2019), p. 80, 84
[^R0039]: Approximate yield criteria for anisotropic metals with prolate or oblate voids (2006), p. 3, 9
[^R0050]: Failure of Metals I: Brittle and Ductile Fracture (2016), p. 1, 4, 21, 22, 26, 29, 30, 35, 39
[^R0054]: Failure analysis based on microvoid growth for sheet metal during uniaxial and biaxial tensile tests (2013), p. 5, 7
[^R0055]: Advanced Failure Prediction Methods in Sheet Metal Forming - 5th Forming Technology Forum Zurich 2012 Proceedings (2012), p. 8, 10, 14, 40, 41, 43
[^R0058]: Numerical analysis of failure in sheet metal forming with experimental validation (2001), p. 2, 5
[^R0332]: Plastic Instability and Fracture in Sheets Stretched over Rigid Punches (1961), p. 43, 53, 56
[^R0339]: The Effect of Degree of Saturation of Terminal Solid Solutions on Susceptibility to Plastic Instability in Pure Shear (1971), p. 46, 49
[^R0340]: Plasticity and Deformation Mechanisms of Ultrafine-Grained Ti in Necking Region Revealed by Digital Image Correlation Technique (2021), p. 12, 13
[^R0374]: High strain rate properties of metals and alloys (2008), p. 15
[^R0407]: Multiscale Modelling in Sheet Metal Forming (ed. D. Banabic) (2016), p. 138, 139, 147, 206, 284, 289, 290
[^R0435]: Investigation of deformation and failure features in hot stamping of AA6082: Experimentation and modelling (2012), p. 2, 3
[^R0443]: Formability and Damage in Electromagnetically Formed AA5754 and AA6111 (2004), p. 1, 9
[^R0446]: Microstructures, Forming Limit and Failure Analyses of Inconel 718 Sheets for Fabrication of Aerospace Components (2017), p. 17
[^R0497]: Single point incremental forming: An assessment of the progress and technology trends from 2005 to 2015 (2017), p. 9
[^R0562]: 5 Load instability and tearing - in Mechanics of Sheet Metal Forming, 2nd ed. (Z. Marciniak, J.L. Duncan, S.J. Hu) (2002), p. 16
