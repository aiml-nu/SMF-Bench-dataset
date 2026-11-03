---
type: Property
title: prestrain
description: Plastic deformation applied to sheet before a subsequent loading or forming step, whose level and path control later hardening, anisotropy, Bauschinger response and forming limits.
tags:
- prestrain
- bauschinger effect
- strain hardening anisotropy
- forming limit curve
- flow stress model
- sheet metal
aliases:
- pre strain
- pre-strain
sources:
- id: R0067
  resource: /references/R0067.md
  title: Bauschinger effect during alternating deformation
- id: R0132
  resource: /references/R0132.md
  title: 'Mechanics of Sheet Metal Forming, Week 3 Lecture 6: Sheet Deformation in Plane Stress'
- id: R0278
  resource: /references/R0278.md
  title: Innovative experimental setup for the investigation of material models with regard to strain hardening behavior
- id: R0287
  resource: /references/R0287.md
  title: Strain path dependency in metal plasticity
- id: R0296
  resource: /references/R0296.md
  title: Investigation of a stress based failure criterion for sheet metal
- id: R0297
  resource: /references/R0297.md
  title: Nonlinear Strain Paths (A/SP 061, Project LM064)
- id: R0349
  resource: /references/R0349.md
  title: Study of Bauschinger Effect in Various Spring Steels
- id: R0412
  resource: /references/R0412.md
  title: Mechanics of Sheet Metal Forming (NPTEL course playlist, NOC)
- id: R0455
  resource: /references/R0455.md
  title: Friction and Lubrication in Sheet Metal Forming
- id: R0456
  resource: /references/R0456.md
  title: Drawbead Forces in Sheet Metal Forming
- id: R0509
  resource: /references/R0509.md
  title: Uncertainty quantification for conical hole expansion test of DP800 sheet metal
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Prestrain is plastic deformation imposed on sheet before a later loading, reverse loading or forming step. Its level and orientation control the subsequent hardening, yield locus shape, r value, Bauschinger response and formability. In flow stress modelling, a small offset strain is added so that previously hardened material starts at a realistic yield strength. [^R0296][^R0456][^R0412]

# Key facts

### Forming limits
- Prestrain shifts and changes the shape of strain based forming limit curves, and the physical reasons are not yet fully understood. [^R0296][^R0296]
- Planar prestrain along the major strain direction sharpens the FLC and leaves the plane strain failure point unchanged, with the minimum shifting only slightly. [^R0296]
- Planar prestrain transverse to the major direction shifts the FLD minimum down and to the right, with the minor-axis location following the minor prestrain nearly one to one. [^R0296]
- Uniaxial prestrain transverse to the major direction shifts the curve down and right; the upward shift of the major-axis minimum is about 10 percent of the major prestrain. [^R0296]
- Equi-biaxial prestrain shifts the curve down and right with a sharper shape than planar cases and little correlation between prestrain amount and shift. [^R0296]
- Prestrain levels studied were 0, 5, 10, 15 and 20 percent uniaxial and 5 and 10 percent equal-biaxial, along rolling, transverse and diagonal directions. [^R0297]
- Pre-straining of DP600 caused strengthening and specimens failed at much lower punch travel in the MUC-test. [^R0278]
- Pre-strain of about von Mises strain 0.098 to 0.121 was chosen, roughly half the uniform elongation of uniaxial tension, to leave enough post-deformation before failure. [^R0278]

### Yield surface and anisotropy
- Prestrain-induced strain-hardening anisotropy depends on the angle between the subsequent stress vector and the prestrain stress vector, regardless of prior anisotropy. [^R0456]
- Prerolled aluminum yield surfaces are asymmetric about the prestrain vector because strain-induced anisotropy superposes on pre-existing sheet anisotropy. [^R0456]
- Prerolled 70/30 brass becomes asymmetric in yield locus as cold-rolling reduction increases, attributed to texture development; such cases fall outside the formulas. [^R0456]
- Prestraining by cold rolling changes the r value and makes it less stable than in virgin material. [^R0456][^R0455]
- Aluminum is very sensitive to a change in deformation mode after prestrain, probably because it has few slip systems. [^R0456][^R0455]
- Stretch-flangeability is governed mainly by ultimate ductility and planar anisotropy, so it is strongly affected by the mode and amount of previous deformation. [^R0456]
- Prestrain by 15 to 30 percent cold rolling changes shrink-flanging behaviour of circular and rectangular blanks compared with virgin material. [^R0455]

### Bauschinger effect
- Bauschinger argued that the drop in elastic limit on reversal grows with the amount of initial deformation, but later studies disagree. [^R0067]
- In some steels the effect decreases with increasing prestrain and stabilises beyond about 1 percent prestrain, while in one study the maximum effect occurred at about 1.5 percent prestrain. [^R0067]
- For steel 20, 7.9 percent tensile prestrain reduced the proportionality limit in compression by 71 percent. [^R0067]
- In torsion of a cylindrical specimen, no statistically significant influence of shear prestrain on the effect was found. [^R0067]
- The macroscopic effect of prestrain appears as increased reloading yield stress, transient hardening, hardening recovery and a shift of failure. [^R0287]
- Prestrain values 0, 0.06, 0.12 and 0.18 were studied in tensile tests on prestrained copper. [^R0287]
- The Bauschinger effect in spring steel was measured at a pre-plastic strain of 1 percent. [^R0349]
- The Bauschinger effect is expected to saturate after a certain plastic prestrain, as the fraction of mobile dislocations becomes constant. [^R0349]

### Hole expansion
- Assumed maximum pre-strain at the hole edge was normally distributed with mean 0.4 and standard deviation 0.05, giving more than 99 percent of values in 0.25 to 0.55. [^R0509]
- Reducing the maximum pre-strain level increases the hole expansion ratio, and maximum pre-strain had a larger effect on HER than hole edge geometry parameter g. [^R0509]

### Flow stress modelling
- The pure power law gives zero stress at zero strain and so does not predict the yield stress of material hardened by an earlier process such as rolling or deep drawing. [^R0412]
- A pre strain term of about 0.008 can be added inside the power law so that the model gives a non-zero starting stress. [^R0412][^R0132]
- The pre strain value is found by fitting the modified model to experimental stress-strain data. [^R0412]

# Equations
- Modified power law: $\bar{\sigma}=K(\epsilon_0+\bar{\epsilon})^n$, where $\bar{\sigma}$ is effective stress, $K$ strength coefficient, $\epsilon_0$ prestrain offset (about 0.008), $\bar{\epsilon}$ effective plastic strain and $n$ hardening exponent. [^R0412]
- Example model: $\bar{\sigma}=600\,(0.008+\bar{\epsilon})^{0.22}$ with $\bar{\sigma}$ in MPa and $\bar{\epsilon}$ effective strain. [^R0412]
- Bauschinger strain parameter: $\beta_\epsilon=\beta/\epsilon_p$, where $\beta$ is the Bauschinger strain and $\epsilon_p$ the plastic prestrain; equals 1.0 when fully reversed and up to 2.0 theoretically. [^R0349]

# Practical guidance
- Fit the prestrain offset $\epsilon_0$ to measured stress-strain data rather than assuming a value. [^R0412]
- Choose prestrain below about half the uniform elongation so enough deformation remains before failure in a second forming step. [^R0278]
- Account for prestrain when predicting stretch-flangeability and hole expansion, since prior deformation strongly affects ductility and planar anisotropy. [^R0456][^R0509]

# Related concepts

- [bauschinger effect](/hardening_microstructure/bauschinger-effect.md)
- [power law hardening](/hardening_microstructure/power-law-hardening.md)
- [strain path dependence](/plasticity/strain-path-dependence.md)
- [transient hardening](/hardening_microstructure/transient-hardening.md)
- [wrinkling](/quality_defects/wrinkling.md)
- [deformation path](/formability_failure/deformation-path.md)
- [bauschinger parameter](/testing_characterisation/bauschinger-parameter.md)
- [work hardening](/hardening_microstructure/work-hardening.md)
- [strain hardening](/hardening_microstructure/strain-hardening.md)
- [MUC-test](/testing_characterisation/muc-test.md)
- [dual phase steel](/hardening_microstructure/dual-phase-steel.md)
- [reloading yield stress](/hardening_microstructure/reloading-yield-stress.md)

[^R0067]: Bauschinger effect during alternating deformation (2022), p. 3, 4
[^R0132]: Mechanics of Sheet Metal Forming, Week 3 Lecture 6: Sheet Deformation in Plane Stress (), p. 10, 11
[^R0278]: Innovative experimental setup for the investigation of material models with regard to strain hardening behavior (2023), p. 3, 4, 5, 7
[^R0287]: Strain path dependency in metal plasticity (2002), p. 2, 3
[^R0296]: Investigation of a stress based failure criterion for sheet metal (2008), p. 28, 29, 30, 31, 33, 36, 37, 40, 41, 65, 67
[^R0297]: Nonlinear Strain Paths (A/SP 061, Project LM064) (2012), p. 7
[^R0349]: Study of Bauschinger Effect in Various Spring Steels (1998), p. 3, 26, 31
[^R0412]: Mechanics of Sheet Metal Forming (NPTEL course playlist, NOC) (2024), p. 80, 92, 93
[^R0455]: Friction and Lubrication in Sheet Metal Forming (1978), p. 46, 47, 51, 52
[^R0456]: Drawbead Forces in Sheet Metal Forming (1978), p. 46, 49, 50, 109, 110, 114
[^R0509]: Uncertainty quantification for conical hole expansion test of DP800 sheet metal (2024), p. 7, 13
