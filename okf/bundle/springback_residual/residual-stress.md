---
type: Phenomenon
title: residual stress
description: Residual stress is the self-equilibrating internal stress that remains in a body or formed part after external loads (except gravity) are removed, arising from non-uniform elastic or plastic deformation, thermal effects or phase transformation.
tags:
- residual stress
- springback
- fatigue
- self-equilibrium
- sheet forming
- stress relief
sources:
- id: R0031
  resource: /references/R0031.md
  title: 'Manufacturing Science-I, Unit-3: Metal Forming Process'
- id: R0067
  resource: /references/R0067.md
  title: Bauschinger effect during alternating deformation
- id: R0084
  resource: /references/R0084.md
  title: Springback and compensation in sheet metal forming reconsidered as an ill-posed problem
- id: R0113
  resource: /references/R0113.md
  title: Phase field modeling of the defect evolution and failure
- id: R0273
  resource: /references/R0273.md
  title: 'Form-Free Metal Shaping Using Additive Sheet Forming (ASF): Experimental Curvature Analysis and Surrogate Models for Thin Steel Sheets'
- id: R0304
  resource: /references/R0304.md
  title: A Review on Residual Stresses in Field of Design and Its Role in Failure Criteria
- id: R0305
  resource: /references/R0305.md
  title: Effects of Residual Stresses Upon Design, Fabrication and Field Service
- id: R0306
  resource: /references/R0306.md
  title: Introduction to Residual Stress
- id: R0307
  resource: /references/R0307.md
  title: Measurement of Residual Stresses Using Fracture Mechanics Weight Functions
- id: R0308
  resource: /references/R0308.md
  title: Analyses of Residual Stresses on Stamped Valves by X-Ray Diffraction and Finite Elements Method
- id: R0309
  resource: /references/R0309.md
  title: Analysis of residual stresses
- id: R0310
  resource: /references/R0310.md
  title: Types of Residual Stresses (Stresstech Bulletin 13)
- id: R0311
  resource: /references/R0311.md
  title: Residual stress and its role in failure
- id: R0312
  resource: /references/R0312.md
  title: The Importance of Residual Stresses (Stresstech Bulletin 7)
- id: R0313
  resource: /references/R0313.md
  title: A Review of Residual Stress Measurement Methods - A Guide to Technique Selection
- id: R0314
  resource: /references/R0314.md
  title: Measuring Inaccessible Residual Stresses Using Multiple Methods and Superposition
- id: R0315
  resource: /references/R0315.md
  title: Understanding the Effect of Residual Stresses on Surface Integrity and How to Measure Them by a Non-Destructive Method
- id: R0319
  resource: /references/R0319.md
  title: On the Application of Flow Forming to the Fabrication of Type B Radioactive Material Package Containment Vessels, Rev. 1
- id: R0348
  resource: /references/R0348.md
  title: Residual Stresses and the Bauschinger Effect
- id: R0352
  resource: /references/R0352.md
  title: Understanding and Controlling End-Flare Error in Rollforming
- id: R0354
  resource: /references/R0354.md
  title: Research on Springback Simulation in Rubber Diaphragm Forming of Aircraft U-Shaped Parts Based on Autoform
- id: R0356
  resource: /references/R0356.md
  title: Post-forming, electro-plastic effect internal stress reduction in AA5754 aluminium alloy
- id: R0397
  resource: /references/R0397.md
  title: Springback Analysis in Bending Through Finite Element Method Based Artificial Neural Networks
- id: R0400
  resource: /references/R0400.md
  title: 'Time-Dependent Springback of Various Sheet Metals: An Experimental Study'
- id: R0405
  resource: /references/R0405.md
  title: Handbook of Flexible and Smart Sheet Forming Techniques (ed. Ajay et al.)
- id: R0411
  resource: /references/R0411.md
  title: A review of the mechanics of metal spinning
- id: R0451
  resource: /references/R0451.md
  title: Springback prediction and validation in hot forming of a double-curved component in alloy 718
- id: R0452
  resource: /references/R0452.md
  title: Springback (AHSS Application Guidelines)
- id: R0490
  resource: /references/R0490.md
  title: Roll Forming Handbook
- id: R0512
  resource: /references/R0512.md
  title: A robust prediction method of surface deflection using stoning simulation and curvature analysis
- id: R0516
  resource: /references/R0516.md
  title: Review of Shearing Processes of High Strength Steel Sheets
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Residual stress is stress that remains inside a body after all external forces, except gravity, have been removed. It arises from non-uniform elastic strain distributions, typically from heterogeneous plastic deformation, thermal contraction or phase transformation during manufacturing. Residual stresses must be self-equilibrated, so tension in one region is balanced by compression elsewhere.[^R0305][^R0309][^R0315]

# Key facts

### Origin and equilibrium
- Residual stresses are a manifestation of non-uniform distribution of elastic strain, since stress relates only to the elastic part of strain.[^R0305][^R0304]
- They arise from misfit (eigen)strains and can act over scales from below the grain size to the full structure.[^R0311]
- They usually originate from heterogeneous plastic deformation, thermal contractions and phase transformations during manufacturing.[^R0309]
- They must be self-equilibrating: net force and net moment over any section are zero.[^R0311][^R0306][^R0348]
- A surface formed in tension ends up in compression, and a surface formed in compression ends up in tension.[^R0310]
- In a free-standing body, a tensile residual stress must be balanced by compression elsewhere.[^R0313]
- Residual stresses arise whenever regions are inhomogeneously deformed elastically or plastically in a permanent way that creates incompatibilities.[^R0306]
- In homogeneous bodies they result from non-uniform plastic deformation; in mechanical and fusion-joined assemblies they are termed contingent stresses because they depend on adjoining members.[^R0305]
- Upon unloading, small grains are in tension while large grains are in compression, because large grains yield first.[^R0113]
- Back-stresses in individual grains arise from non-uniform plastic deformation of a polycrystal; in bending, macroscopic residual stresses form across the section after unloading.[^R0067]
- When a bar is plastically stressed in tension and unloaded, outer fibres that yielded first are pushed into compression, with balancing tension inside.[^R0348]
- Pipe forming produces unequal strain across the wall thickness, which itself causes high residual stresses.[^R0067]
- Quenching of steel or aluminium produces surface compressive residual stresses balanced by bulk tension.[^R0313]
- For thicker plates more inherent strain remains as residual stress with less visible deformation than in thin sheets.[^R0273]
- Residual stresses increase with the ratio of sheet thickness to die radius.[^R0400]

### Interaction with applied loads
- Residual stresses add algebraically to applied stresses as long as their sum does not exceed the elastic limit; total stress is the sum of service and residual stresses.[^R0315][^R0310][^R0306]
- They can add to or subtract from applied stresses, so failure often occurs when they combine critically with applied stresses or undetected defects.[^R0311][^R0304]
- Whether a residual stress helps or harms depends on loading direction: same-direction loading is reduced, opposite-direction loading is increased.[^R0304]
- Residual stresses can cause local yielding at applied stresses well below the stress-free elastic limit.[^R0305]
- Gradual in-service relief of residual stresses can cause distortion and malfunction.[^R0305]
- Residual stresses after release gradually decrease as the product shape changes, so post-release deformation is close to creep.[^R0400]
- Higher strength steels show a stronger Bauschinger effect largely because of larger residual stresses from forming.[^R0067]

### Effects on performance
- Compressive near-surface residual stresses improve fatigue and stress corrosion resistance, while tensile ones accelerate crack nucleation and reduce fatigue life.[^R0311][^R0315][^R0313]
- Compressive surface stress closes surface cracks, but excessive compression can cause cohesive or adhesive failure of coatings.[^R0309]
- Tensile residual stress above the elastic limit causes cracking in coatings perpendicular to the tensile direction.[^R0309]
- Residual stresses commonly affect fatigue, stress corrosion cracking, distortion and loss of structural stability, often as hidden problems appearing in service.[^R0312][^R0307]
- They promote brittle fracture, fatigue, stress corrosion cracking and wear.[^R0307]
- Residual stresses after metal forming can significantly affect mechanical performance and part lifetime.[^R0308]
- Residual stresses can be beneficial or detrimental depending on sign, magnitude and distribution.[^R0312][^R0309]
- Cold work leaves significant residual stress and strain, while recovery can significantly reduce them.[^R0319]
- Cold working may produce undesirable residual stresses, whereas hot working leaves none in the material.[^R0031]
- Hot forming produces lower residual stresses than cold forming because of stress relaxation at high temperature.[^R0451]
- Cold-blanked 1 GPa, 1.2 GPa and 1.5 GPa sheets show high tensile residual stress on the fracture surface, whereas laser-cut edges show compressive residual stress; processes improving sheared edge quality reduce tensile stress and help prevent delayed cracking.[^R0516]
- Cast and welded components with no external load may fail catastrophically due to residual stresses.[^R0310]
- Axial residual stresses in girth welds on piping drive circumferential crack growth.[^R0314]

### Sheet forming, springback and measurement
- After tool removal, internal stresses remain and must be predicted together with springback geometry; the unloading elastic modulus plays a decisive role in springback estimation.[^R0084]
- Residual principal stresses induce elastic strain recovery after forming, and the direction of the maximum principal stress governs the direction and magnitude of recovery.[^R0354]
- Residual stresses affect both springback and fatigue life of spun products.[^R0411]
- Surface disturbances such as high and low spots and oil canning develop from local residual stress patterns in Class-A panels.[^R0452]
- Accuracy of surface deflection prediction depends mainly on how accurately residual stress is computed by the forming analysis.[^R0512]
- Forming order affects residual stress; forming stiffer beads late reduces residual stress in the profile.[^R0490]
- Pre-stretching with tensile forces during hybrid forming reduces residual stress.[^R0405]
- The maximum residual stress in an alloy 718 part dropped by 46% once blank temperature was stable and by a further 6% at the end of holding.[^R0451]
- Plastic deformation during roll forming causes residual stresses that produce bowing, twisting, waviness and end flare, most visible after cutting.[^R0352]
- Measurement by successive layer removal uses the curvature change of the bar; total stress at a layer equals original stress plus length-change stress plus moment-release stress, with the bending component varying linearly through thickness.[^R0348]
- Measurement techniques usually infer stress from measured strains using Young's modulus and Poisson's ratio.[^R0313]
- Residual stress in a sheet forming study was taken as the von Mises equivalent stress after forming, to integrate the multiaxial state.[^R0308]
- Stress reduction in AA5754H22 in stress-relaxation tests was about 10% at about 2200 A·ms/mm², 30% at about 4500 A·ms/mm² and 60–65% at about 5500–6500 A·ms/mm².[^R0356]
- Notes on whether residual stresses are generally benign or harmful differ: some sources describe them as usually unwanted, others as deliberately introduced beneficial compression.[^R0311][^R0312]

# Equations
- Total axial stress at layer z for bar thickness w: $\sigma(z,w)=\sigma'(z)+\sigma(w)+C(w)E\left(\frac{t}{2}-z\right)$, where $\sigma'(z)$ is the original stress, $\sigma(w)$ the stress from length change on layer removal, $C(w)$ the equilibrium curvature, $E$ the modulus of elasticity, $t$ the original thickness and $z$ the layer position.[^R0348]
- Fractional stress reduction in stress-relaxation tests: $\Delta\sigma = \frac{\sigma_{Ref}-\sigma_{PFEPE}}{\sigma_{Ref}} = \frac{\sigma_{Gap}}{\sigma_{Ref}} = \frac{F_{Gap}}{F_{Ref}}$, where $\sigma_{Ref}$ is the reference relaxation stress, $\sigma_{PFEPE}$ the stress after pulse and temperature dissipation, $\sigma_{Gap}$ their difference, $F_{Ref}$ the reference force and $F_{Gap}$ the force gap.[^R0356]

# Practical guidance
- Stress relief is applied when residual stresses are harmful, while compressive stresses can be deliberately introduced by peening to increase safety margins.[^R0311][^R0305]
- Residual stress should be controlled or measured to avoid unwanted results, and beneficial effects can be exploited through suitable processes.[^R0312]
- Reliable measurement with minimal surface damage is important because residual stresses are harder to predict than service stresses.[^R0304]
- Designs usually assume a stress-free surface, but residual stresses may be present depending on manufacturing.[^R0315]
- Recovery treatments can significantly reduce residual stresses.[^R0319]

# Related concepts

- [springback](/springback_residual/springback.md)
- [plastic deformation](/plasticity/plastic-deformation.md)
- [bauschinger effect](/hardening_microstructure/bauschinger-effect.md)
- [macro residual stress](/springback_residual/macro-residual-stress.md)
- [stress corrosion cracking](/formability_failure/stress-corrosion-cracking.md)
- [x-ray diffraction](/testing_characterisation/x-ray-diffraction.md)
- [cold working](/hardening_microstructure/cold-working.md)
- [eigenstrain](/plasticity/eigenstrain.md)
- [micro residual stress](/springback_residual/micro-residual-stress.md)
- [distortion](/quality_defects/distortion.md)
- [fatigue strength](/formability_failure/fatigue-strength.md)
- [fatigue life](/formability_failure/fatigue-life.md)

[^R0031]: Manufacturing Science-I, Unit-3: Metal Forming Process (2020), p. 3, 4
[^R0067]: Bauschinger effect during alternating deformation (2022), p. 3, 5, 6, 8
[^R0084]: Springback and compensation in sheet metal forming reconsidered as an ill-posed problem (2021), p. 4
[^R0113]: Phase field modeling of the defect evolution and failure (2016), p. 39
[^R0273]: Form-Free Metal Shaping Using Additive Sheet Forming (ASF): Experimental Curvature Analysis and Surrogate Models for Thin Steel Sheets (), p. 2, 4
[^R0304]: A Review on Residual Stresses in Field of Design and Its Role in Failure Criteria (2018), p. 1, 2
[^R0305]: Effects of Residual Stresses Upon Design, Fabrication and Field Service (1974), p. 1, 2, 3, 44
[^R0306]: Introduction to Residual Stress (1987), p. 1, 2, 10
[^R0307]: Measurement of Residual Stresses Using Fracture Mechanics Weight Functions (2000), p. 1
[^R0308]: Analyses of Residual Stresses on Stamped Valves by X-Ray Diffraction and Finite Elements Method (2006), p. 2, 6
[^R0309]: Analysis of residual stresses (2012), p. 1
[^R0310]: Types of Residual Stresses (Stresstech Bulletin 13) (), p. 1, 2
[^R0311]: Residual stress and its role in failure (2007), p. 2, 4, 5, 24, 26, 31, 46, 47, 48
[^R0312]: The Importance of Residual Stresses (Stresstech Bulletin 7) (), p. 1, 2
[^R0313]: A Review of Residual Stress Measurement Methods - A Guide to Technique Selection (2001), p. 4, 5, 6
[^R0314]: Measuring Inaccessible Residual Stresses Using Multiple Methods and Superposition (2011), p. 1, 4, 6
[^R0315]: Understanding the Effect of Residual Stresses on Surface Integrity and How to Measure Them by a Non-Destructive Method (2008), p. 2, 15
[^R0319]: On the Application of Flow Forming to the Fabrication of Type B Radioactive Material Package Containment Vessels, Rev. 1 (2010), p. 5, 6
[^R0348]: Residual Stresses and the Bauschinger Effect (1965), p. 7, 8, 45, 46, 56, 57, 79
[^R0352]: Understanding and Controlling End-Flare Error in Rollforming (2025), p. 1, 2
[^R0354]: Research on Springback Simulation in Rubber Diaphragm Forming of Aircraft U-Shaped Parts Based on Autoform (2025), p. 9, 10
[^R0356]: Post-forming, electro-plastic effect internal stress reduction in AA5754 aluminium alloy (2022), p. 3, 4, 8, 10
[^R0400]: Time-Dependent Springback of Various Sheet Metals: An Experimental Study (2020), p. 6
[^R0405]: Handbook of Flexible and Smart Sheet Forming Techniques (ed. Ajay et al.) (2023), p. 26, 80
[^R0411]: A review of the mechanics of metal spinning (2010), p. 11, 12
[^R0451]: Springback prediction and validation in hot forming of a double-curved component in alloy 718 (2021), p. 1, 2, 15
[^R0452]: Springback (AHSS Application Guidelines) (2021), p. 3, 7, 8
[^R0490]: Roll Forming Handbook (2005), p. 152
[^R0512]: A robust prediction method of surface deflection using stoning simulation and curvature analysis (2015), p. 7
[^R0516]: Review of Shearing Processes of High Strength Steel Sheets (2020), p. 9, 10, 13
