---
type: Phenomenon
title: strain localization
description: Concentration of plastic strain into a narrow band or neck that precedes sheet fracture, after loss of stability.
tags:
- strain localization
- necking
- shear band
- forming limit
- bifurcation
- sheet metal
aliases:
- strain localisation
sources:
- id: R0003
  resource: /references/R0003.md
  title: Developing a physics-based model within a crystal plasticity finite element framework to analyze texture evolution and deformation heterogeneity in dual-phase steel materials
- id: R0006
  resource: /references/R0006.md
  title: Microstructure Clones
- id: R0017
  resource: /references/R0017.md
  title: Microstructural Modelling of Dual-Phase Steels through Polycrystalline Plasticity at RVE Level
- id: R0055
  resource: /references/R0055.md
  title: Advanced Failure Prediction Methods in Sheet Metal Forming - 5th Forming Technology Forum Zurich 2012 Proceedings
- id: R0337
  resource: /references/R0337.md
  title: 'Investigation and comparative analysis of plastic instability criteria: Application to forming limit diagrams'
- id: R0343
  resource: /references/R0343.md
  title: Necking of an Elastoplastic Metal Bar (Nonlinear Structural Materials Module Application Library)
- id: R0352
  resource: /references/R0352.md
  title: Understanding and Controlling End-Flare Error in Rollforming
- id: R0407
  resource: /references/R0407.md
  title: Multiscale Modelling in Sheet Metal Forming (ed. D. Banabic)
- id: R0455
  resource: /references/R0455.md
  title: Friction and Lubrication in Sheet Metal Forming
- id: R0456
  resource: /references/R0456.md
  title: Drawbead Forces in Sheet Metal Forming
- id: R0498
  resource: /references/R0498.md
  title: Application of Electrohydraulic Forming for low volume and prototype parts
- id: R0579
  resource: /references/R0579.md
  title: 'Chapter 8: sheetmetal formability tests - in Metal Forming Analysis (R.H. Wagoner, J.-L. Chenot)'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Strain localization is the concentration of plastic strain into a narrow zone, such as a neck, shear band or thickness-imperfection band, after the material loses homogeneous deformation stability. It is considered to precede sheet breakage and is generally unfavourable in metal forming [^R0055]. Localization can be analysed as a bifurcation from homogeneous deformation or as growth of an initial thickness imperfection [^R0055][^R0337]. In numerical models it is mesh-dependent unless regularised [^R0343].

# Key facts

### Sequence and location
- Tube expansion proceeds through uniform straining, bulge formation, a localised neck, shear bands, and then fracture by void growth and coalescence [^R0456].
- Neck width depends on sheet thickness only; bulge length depends on tube diameter only [^R0456].
- After instability, strain localises in the neck in a quasi-stable stage while material outside the neck slowly unloads elastically [^R0456].
- In dual-phase steels, localization occurs mostly in the ferrite matrix at sharp martensite ends and between martensite islands [^R0017][^R0003].
- In a twinned polycrystal, strain first localised in the twin grain before spreading into parent grains as loading increased [^R0006]; in another clone set, a shear band formed in the parent grain above the twin boundary at about 2.8% global strain [^R0006].

### Controlling factors
- Strain-rate sensitivity (m > 0) delays localization compared with a rate-insensitive material (m = 0), increasing the limit strain adjacent to the groove [^R0456][^R0455].
- A strain gradient along the groove is stabilizing, producing additional shear stresses that promote a more uniform strain distribution [^R0456][^R0455].
- Friction directed towards the groove delays localization and raises the limit strain outside the neck, while unfavorable friction directions accelerate it [^R0455].
- Initial inhomogeneity, concentrated tool pressure and unfavorable friction direction accelerate localization [^R0456].
- A lower critical hardening rate favours earlier localization [^R0456].
- Material imperfections and geometric non-uniformity of the sheet trigger growth of thickness non-uniformity leading to localization [^R0456]; strain rate effects and imperfections are both reported to influence it [^R0455].
- Limit strains increase as initial thickness imperfection decreases and saturate toward bifurcation strains; below about 1e-3 the imperfection sensitivity is negligibly small (below 10% difference) [^R0055].
- Increasing inhomogeneity of the initial ferrite orientation accelerates mobile dislocation growth and produces more localised plastic deformation [^R0003].
- Delaying the evolution of the groove stress mode delays localization [^R0407].

### Discontinuities and softening
- Localization can be regarded as a discontinuity of mechanical fields across a band [^R0337].
- For associative plasticity with a smooth yield surface, localization requires softening, which can come from vertex yield surfaces or damage coupling [^R0337].
- Bifurcation-based localization criteria are restricted to strain rate-independent materials [^R0337].

### Discrete and statistical behaviour
- During PLC flow, each stress drop in a constant strain-rate test coincides with nucleation and buildup of a strain band; during quasistatic stress increase the bands remain unchanged, giving cyclic strain accumulation [^R0407].
- In numerical simulations, the strain rate inside a new band during a stress drop can reach several hundred to several thousand times the imposed strain rate [^R0407].
- Localization is a statistical process, so experiments must be repeated several times [^R0579].
- Simulations model initial thickness non-uniformity with random element thicknesses between 0.98 and 1.00 with an approximately normal overall distribution [^R0579].
- A length scale in the material model limits localization to a predefined width and keeps the solution mesh-objective; the implicit gradient nonlocal plasticity model with length scale 0.15 mm was used [^R0343].
- Without regularisation, deformation localises into the narrowest band the mesh allows, such as one row of elements or Gauss points [^R0343].

### Consequences
- Localized strain maxima can cause localized thinning, edge waviness and possible surface defect initiation [^R0352].
- Heavily stretched areas with strain localization in deep, smooth-radius cavities formed close to plane strain can split [^R0498].
- In PLC flow, narrow bands nucleate during stress drops and propagate along the specimen in a go-and-stop manner [^R0407].

# Equations
- $\det[A]=0$: localization condition [^R0055]; $A$ is the compatibility matrix of the band equations, and the first occurrence defines the onset of localization and the limit strain.
- $\det(N\cdot T_d\cdot N)=0$: localization condition [^R0337]; $N$ is the band normal and $T_d$ is the nominal-stress tangent modulus, so localization corresponds to a singular acoustic tensor.

# Practical guidance
- Adding forming stations spreads plastic deformation over a longer forming length, which minimizes strain localization and reduces end flare [^R0352].

# Related concepts

- [necking](/formability_failure/necking.md)
- [forming limit diagram](/formability_failure/forming-limit-diagram.md)
- [Marciniak-Kuczynski model](/formability_failure/marciniak-kuczynski-model.md)
- [strain rate sensitivity](/rate_temperature/strain-rate-sensitivity.md)
- [forming limit curve](/formability_failure/forming-limit-curve.md)
- [martensite phase effect on ferrite deformation](/hardening_microstructure/martensite-phase-effect-on-ferrite-deformation.md)
- [coefficient of variation](/testing_characterisation/coefficient-of-variation.md)
- [initial crystal orientation effect](/hardening_microstructure/initial-crystal-orientation-effect.md)
- [twin](/hardening_microstructure/twin.md)
- [schmid factor](/plasticity/schmid-factor.md)
- [shear band](/formability_failure/shear-band.md)
- [digital image correlation](/testing_characterisation/digital-image-correlation.md)

[^R0003]: Developing a physics-based model within a crystal plasticity finite element framework to analyze texture evolution and deformation heterogeneity in dual-phase steel materials (2023), p. 88, 90, 114
[^R0006]: Microstructure Clones (2025), p. 4, 5, 6
[^R0017]: Microstructural Modelling of Dual-Phase Steels through Polycrystalline Plasticity at RVE Level (2019), p. 48, 56
[^R0055]: Advanced Failure Prediction Methods in Sheet Metal Forming - 5th Forming Technology Forum Zurich 2012 Proceedings (2012), p. 56, 57, 58, 59, 60, 61
[^R0337]: Investigation and comparative analysis of plastic instability criteria: Application to forming limit diagrams (2014), p. 3, 13
[^R0343]: Necking of an Elastoplastic Metal Bar (Nonlinear Structural Materials Module Application Library) (2023), p. 4, 11
[^R0352]: Understanding and Controlling End-Flare Error in Rollforming (2025), p. 5, 6, 7
[^R0407]: Multiscale Modelling in Sheet Metal Forming (ed. D. Banabic) (2016), p. 256, 257, 356, 373
[^R0455]: Friction and Lubrication in Sheet Metal Forming (1978), p. 225, 226, 227, 228, 412, 413
[^R0456]: Drawbead Forces in Sheet Metal Forming (1978), p. 219, 220, 222, 225, 226, 229, 411
[^R0498]: Application of Electrohydraulic Forming for low volume and prototype parts (2018), p. 3, 4
[^R0579]: Chapter 8: sheetmetal formability tests - in Metal Forming Analysis (R.H. Wagoner, J.-L. Chenot) (2001), p. 26
