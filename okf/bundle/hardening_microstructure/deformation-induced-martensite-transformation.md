---
type: Phenomenon
title: deformation-induced martensite transformation
description: Strain-driven transformation of metastable austenite to body-centred tetragonal martensite during plastic forming, which raises work hardening and delays fracture in TRIP-type steels.
tags:
- trip steel
- martensite
- retained austenite
- work hardening
- stress state
- phase transformation
sources:
- id: R0289
  resource: /references/R0289.md
  title: Deformation mode and strain path dependence of martensite phase transformation in a medium manganese TRIP steel
- id: R0357
  resource: /references/R0357.md
  title: Prediction of the influence of strain magnitude and strain path on the resulting microstructure and post-forming mechanical behavior of RA containing high formability steels
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Deformation induced martensite transformation is the strain-driven conversion of metastable retained austenite into body-centred tetragonal martensite during plastic straining in TRIP-type steels [^R0289][^R0357]. The transformation proceeds by a diffusionless shear and enhances work hardening, which delays fracture [^R0289]. It is triggered when the combined chemical and mechanical free energy change reaches a critical barrier, and it locally relaxes stress in the surrounding austenite [^R0357].

# Key facts

### Triggering and mechanics
- Transformation is triggered when the total Gibbs free energy change, chemical plus mechanical, reaches a critical energy barrier; the mechanical part depends on von Mises and hydrostatic stress [^R0357].
- Tensile hydrostatic stress promotes transformation by increasing the mechanical energy available, whereas compressive hydrostatic stress inhibits it [^R0357].
- Transformation is accompanied by an inelastic Bain deformation with a volume change of about 4 percent, which locally relaxes stress in the surrounding austenite element [^R0357].
- Each of the 24 transformation variants forms a twinned pair with a unique partner, giving 24 twinned transformation systems in the model [^R0357].

### Stress state dependence
- In QP980, uniaxial tension transforms much more austenite than compression, so the initial hardening rate in tension is reduced and after about 5 percent strain the tensile stress can exceed the compressive curve [^R0357].
- Under compression the Bain deformation is obstructed, so the transformation is inhibited and the stress-strain curve is less affected by transformation [^R0357].

### Observed transformation in a 10 wt% Mn TRIP steel
- In a 10 wt% Mn TRIP steel stamped at 1 mm/s, the retained austenite volume fraction decreased with plastic strain; the largest decrease (59%) occurred under biaxial tension following a bilinear strain path [^R0289].

### Transformation pathway
- Some austenite transforms through an intermediate epsilon-martensite step, which then transforms to alpha-prime martensite at shear band intersections [^R0289].

# Equations
- $\Delta G_{chem}+\Delta G_{mech}=\Delta G_{crit}$ [^R0357]: transformation initiates when the chemical driving force plus mechanical work from applied stress reaches the critical energy barrier; $\Delta G_{chem}$ is the chemical free energy change, $\Delta G_{mech}$ the mechanical work, and $\Delta G_{crit}$ the critical energy.
- $f_{\alpha'}=\frac{\sum\Delta\varepsilon}{\Delta\varepsilon_{MT}}$ [^R0357]: volume fraction of transformed martensite, where $\sum\Delta\varepsilon$ is the accumulated applied strain since transformation start and $\Delta\varepsilon_{MT}$ is the strain needed for full transformation; $f_\gamma = 1 - f_{\alpha'}$ is the remaining austenite fraction [^R0357].

# Related concepts

- [strain path](/formability_failure/strain-path.md)
- [retained austenite volume fraction](/hardening_microstructure/retained-austenite-volume-fraction.md)
- [deformation mode](/plasticity/deformation-mode.md)
- [transformation-induced plasticity](/hardening_microstructure/transformation-induced-plasticity.md)
- [retained austenite](/hardening_microstructure/retained-austenite.md)
- [stress triaxiality](/formability_failure/stress-triaxiality.md)
- [hydrostatic stress](/plasticity/hydrostatic-stress.md)
- [fresh martensite](/hardening_microstructure/fresh-martensite.md)

[^R0289]: Deformation mode and strain path dependence of martensite phase transformation in a medium manganese TRIP steel (2018), p. 1, 2, 8, 11
[^R0357]: Prediction of the influence of strain magnitude and strain path on the resulting microstructure and post-forming mechanical behavior of RA containing high formability steels (2023), p. 10, 12, 13, 14, 18, 24, 31
