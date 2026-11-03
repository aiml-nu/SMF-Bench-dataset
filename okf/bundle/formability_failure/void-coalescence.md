---
type: Phenomenon
title: void coalescence
description: Void coalescence is the final stage of ductile fracture in which growing micro-voids join through localized plastic flow in the intervoid ligaments, forming cracks.
tags:
- ductile fracture
- void coalescence
- void growth
- ligament necking
- gtn model
- fracture criteria
sources:
- id: R0050
  resource: /references/R0050.md
  title: 'Failure of Metals I: Brittle and Ductile Fracture'
- id: R0054
  resource: /references/R0054.md
  title: Failure analysis based on microvoid growth for sheet metal during uniaxial and biaxial tensile tests
- id: R0058
  resource: /references/R0058.md
  title: Numerical analysis of failure in sheet metal forming with experimental validation
- id: R0407
  resource: /references/R0407.md
  title: Multiscale Modelling in Sheet Metal Forming (ed. D. Banabic)
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Void coalescence is the joining of growing voids into larger cavities or cracks, forming the final stage of ductile fracture. It occurs when plastic flow localises in the intervoid ligaments, accelerating void growth and linking. It is one of the two ductile failure modes, alongside plastic instability [^R0050].

# Key facts

### Onset and criteria
- Predicting failure by void growth alone overestimates ductility, so a coalescence criterion based on ligament strain localization is needed [^R0050].
- Thomason's criterion assumes plastic flow restricted to intervoid ligaments with the regions above and below the voids rigid [^R0050].
- Coalescence onset is often modelled by a limit load: sound regions become rigid when stress reaches the maximum the porous layer can support [^R0407].
- Rapid coalescence occurs at a critical void volume fraction, which the GTN model treats as a separate parameter [^R0054].
- Typical critical void growth ratios (R/R0)c used in failure models lie between 1.2 and 2.0, and critical porosity fc is lower than the impingement value of about 0.6 [^R0050].
- Coalescence is a sequential and statistical process, with first events in void clusters or high triaxiality zones [^R0050].

### Modes
- Void coalescence occurs by internal necking of the intervoid ligament, internal shearing of the ligament, or necklace coalescence where voids link along their length [^R0050][^R0050].
- Necklace coalescence is thought to be more benign to ductility, though combined with directional internal necking it could drive ductile delamination [^R0050].
- In a round notched bar, coalescence of the largest voids marks the knee in the load-displacement curve and the onset of a macroscopic crack [^R0050].

### Void fractions and strains
- Most metallic alloys have initial void volume fraction below 1e-2 and fail by void-by-void coalescence rather than multiple void interaction [^R0050].
- Multiple void interaction gives typical fracture strains of about 0.1 to 0.25, whereas void-by-void coalescence at a crack tip in HSLA steels reached local fracture strains of about 0.4 to 0.75 [^R0050].
- For initially flat voids, a wide range of particle volume fractions leads to coalescence under uniaxial tension, while rounded voids give an abrupt transition at a threshold porosity [^R0050].
- Under rate-insensitive uniaxial tension, coalescence occurs before necking if particle volume fraction is high enough, e.g. above 23% for n=0.1 and above 17% for n=0.3 [^R0050].

### Dependence on model
- The critical void volume fraction is found by fitting tensile load-displacement or engineering strain curves, but it is not unique and depends on the nucleation model and its parameters [^R0058].
- For titanium, the Gurson-Tvergaard model with a normal-distribution nucleation law and with a continuous nucleation law gave virtually identical load-displacement curves but different critical void fractions (0.044 vs 0.0274) [^R0058].
- The critical void volume fraction depends strongly on stress triaxiality and strain state, so it is an indirect parameter and not a material constant [^R0058].

### Context
- Failure by instability is ubiquitous in metalworking, while failure by void coalescence is common in structural materials; this distinction may explain differences in modelling approaches [^R0050].

# Equations
- $\sigma_{33} - \sigma_T = 0$ is the Thomason coalescence condition [^R0050], where $\sigma_{33}$ is the largest tensile stress in the ligament-normal direction and $\sigma_T$ is the critical limit-load stress, which depends on the ligament parameter $\chi$ and the aspect ratio $w$ [^R0050].

# Related concepts

- [ductile fracture](/formability_failure/ductile-fracture.md)
- [stress triaxiality](/formability_failure/stress-triaxiality.md)
- [gurson model](/formability_failure/gurson-model.md)
- [void nucleation](/formability_failure/void-nucleation.md)
- [void growth](/formability_failure/void-growth.md)
- [gurson tvergaard needleman model](/formability_failure/gurson-tvergaard-needleman-model.md)
- [void growth rate](/formability_failure/void-growth-rate.md)
- [strain hardening exponent](/hardening_microstructure/strain-hardening-exponent.md)
- [internal necking](/formability_failure/internal-necking.md)
- [ductile fracture locus](/formability_failure/ductile-fracture-locus.md)
- [necking](/formability_failure/necking.md)
- [thomason plastic limit-load model](/formability_failure/thomason-plastic-limit-load-model.md)

[^R0050]: Failure of Metals I: Brittle and Ductile Fracture (2016), p. 1, 5, 34, 35, 37, 42, 58, 59, 60, 66, 67, 74, 117
[^R0054]: Failure analysis based on microvoid growth for sheet metal during uniaxial and biaxial tensile tests (2013), p. 7
[^R0058]: Numerical analysis of failure in sheet metal forming with experimental validation (2001), p. 2, 3, 11, 12, 16, 17
[^R0407]: Multiscale Modelling in Sheet Metal Forming (ed. D. Banabic) (2016), p. 279, 290
