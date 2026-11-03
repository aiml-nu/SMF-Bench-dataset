---
type: Model
title: fracture locus
description: A curve or surface relating equivalent strain at fracture to stress state (mainly triaxiality, and Lode parameter in some formulations), used to predict ductile fracture onset.
tags:
- fracture locus
- ductile fracture
- stress triaxiality
- equivalent strain
- forming limit
- fe prediction
sources:
- id: R0017
  resource: /references/R0017.md
  title: Microstructural Modelling of Dual-Phase Steels through Polycrystalline Plasticity at RVE Level
- id: R0050
  resource: /references/R0050.md
  title: 'Failure of Metals I: Brittle and Ductile Fracture'
- id: R0055
  resource: /references/R0055.md
  title: Advanced Failure Prediction Methods in Sheet Metal Forming - 5th Forming Technology Forum Zurich 2012 Proceedings
- id: R0407
  resource: /references/R0407.md
  title: Multiscale Modelling in Sheet Metal Forming (ed. D. Banabic)
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
The fracture locus is a curve or surface in equivalent strain and stress triaxiality space (in some formulations also including the Lode parameter) that separates safe from fractured states. It gives the equivalent strain at fracture as a function of stress state and is used to predict ductile fracture. It is typically obtained by fitting experimental data [^R0407][^R0017].

# Key facts

### Definition and form
- Fracture loci are expressed as functions of equivalent strain and stress triaxiality [^R0017].
- The fracture locus is obtained by fitting experimental data of average stress triaxiality versus equivalent strain to fracture for a given material [^R0407].
- Stress state is described by triaxiality and the Lode parameter in some formulations [^R0050].

### Dependence on microstructure and modelling
- Intrinsic fracture loci depend on the initial void aspect ratio, the initial void spacing ratio, the strain hardening exponent, the particle volume fraction and the elastic modulus to yield ratio [^R0050].
- Accounting for void nucleation with a critical nucleation stress changes the predicted intrinsic fracture locus [^R0050].
- Typical fracture loci are obtained using uncoupled models such as the Beremin model and an extended model with parameters k=0.854, kappa=sqrt(3) and beta=1/3 [^R0050].

### Application in upsetting
- In upsetting, fracture loci lie parallel to the strain path for frictionless homogeneous compression, and fracture occurs when nonlinear strain paths cross the fracture line [^R0050].
- Plane strain is the intercept of the upsettability limit curve with the ordinate axis [^R0050].

### Application in FE prediction (DP980 case)
- The fracture locus for DP980 was constructed from fracture strains of in-plane shear, central hole and plane strain specimens and implemented in FE analysis to predict fracture strokes of nine specimen types [^R0055].
- Predicted fracture strokes for DP980 specimens had a maximum error of 4.90% against experiments, and fracture initiation locations were predicted correctly [^R0055].

# Practical guidance
- Construct the locus from fracture strains measured on specimens covering a range of stress states (for example in-plane shear, central hole and plane strain specimens), then implement it in FE analysis to predict fracture onset [^R0055].

# Related concepts

- [stress triaxiality](/formability_failure/stress-triaxiality.md)
- [ductile fracture](/formability_failure/ductile-fracture.md)
- [lode parameter](/formability_failure/lode-parameter.md)
- [ductile fracture by void growth and coalescence](/formability_failure/ductile-fracture-by-void-growth-and-coalescence.md)
- [void nucleation](/formability_failure/void-nucleation.md)

[^R0017]: Microstructural Modelling of Dual-Phase Steels through Polycrystalline Plasticity at RVE Level (2019), p. 84
[^R0050]: Failure of Metals I: Brittle and Ductile Fracture (2016), p. 27, 133, 135, 136, 137
[^R0055]: Advanced Failure Prediction Methods in Sheet Metal Forming - 5th Forming Technology Forum Zurich 2012 Proceedings (2012), p. 40, 41, 42
[^R0407]: Multiscale Modelling in Sheet Metal Forming (ed. D. Banabic) (2016), p. 321
