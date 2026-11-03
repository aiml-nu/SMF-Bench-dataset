---
type: Phenomenon
title: stress relaxation
description: Stress relaxation is the decay of stress in a component or deformed material held at constant strain or displacement, driven mainly by creep, dislocation rearrangement, or elastic release after material removal.
tags:
- stress relaxation
- creep
- residual stress
- springback
- hot forming
- dislocations
sources:
- id: R0013
  resource: /references/R0013.md
  title: Microstructure-informed, predictive crystal plasticity finite element model of fatigue-dwells
- id: R0314
  resource: /references/R0314.md
  title: Measuring Inaccessible Residual Stresses Using Multiple Methods and Superposition
- id: R0363
  resource: /references/R0363.md
  title: 'High Voltage, High Hopes: A Cautionary Tale of Through-Thickness Electroplastic for Springback Reduction'
- id: R0400
  resource: /references/R0400.md
  title: 'Time-Dependent Springback of Various Sheet Metals: An Experimental Study'
- id: R0451
  resource: /references/R0451.md
  title: Springback prediction and validation in hot forming of a double-curved component in alloy 718
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Stress relaxation is the decrease of stress while strain or displacement is held constant. In the notes it appears in several senses: decay of stress during a dwell at high temperature driven by creep, decay of internal stresses in deformed metal (accelerable by pulsed current), change in residual stress after material removal or cutting, and decrease of flow stress in a held deformed sheet. In hot forming it is used to reduce residual stresses and springback.

# Key facts

### Hot forming and alloy 718
- In alloy 718 stress relaxation tests (L direction, strain rate 1.4e-3 1/s, 800-900 °C, up to 3% engineering strain), stress decays with hold time and the data were extrapolated to 900 s.[^R0451]
- Alloy 718 showed a quite low stress relaxation rate at 800 °C, so a higher forming temperature is needed for a suitable rate, partly due to dynamic strain aging.[^R0451]
- A scale factor of 0.257, derived from the difference between initial and final true stress in the relaxation tests, was applied to scale down residual stresses from the hot forming simulation.[^R0451]
- The scale factor controls both magnitude and speed of residual stress relaxation and so affects predicted springback; a more advanced method based on nodal temperature and strain is needed.[^R0451]
- The predicted-versus-measured springback difference may stem from assuming isothermal stress relaxation while the part is actually non-isothermal.[^R0451]

### Creep-driven relaxation in 316H
- Single strain-dwell tests on 316H at 550 °C were conducted at 250, 246 and 230 MPa load-up stresses, with dwell times of about 1055, 26 and 14310 hours respectively.[^R0013]
- Early relaxation (under about 100 hours) and saturation at later times (over about 500 hours) were both captured by the calibrated model, indicating correct balance of glide, creep and recovery.[^R0013]
- Relaxation is more dominant in long dwells, so recovery parameters are calibrated from dwells longer than about 1000 hours.[^R0013]

### Residual stress after cutting
- Stresses after cutting relax elastically, and the cut must not introduce significant stresses.[^R0314]
- At a free surface the stress relaxes fully for the normal component but only partially for transverse components.[^R0314]
- Anisotropic plastic behaviour made the measured stresses in the validation disk asymmetric, with hoop and radial stresses differing at the centre.[^R0314]

### Dislocation structure and pulsed current
- Dislocation tangles evolve into cell structures through rearrangement and annihilation, and dislocation networks dissolve by glide and climb under localized energy input.[^R0363]
- Low-energy pulses (below about 4000 A·ms/mm²) restructure low-angle grain boundaries and dislocation networks without altering grain morphology.[^R0363]

### Sheet relaxation by material
- In uniaxial tests, a sheet stretched to 0.1 strain and held for 600 min lost about 27% (CP-Ti), 24% (Mg alloy), 12% (steel) and 6% (Al alloy) of its normalized stress.[^R0400]
- Relaxation was more pronounced for CP-Ti and Mg alloy, which are hcp metals, than for steel and Al alloy.[^R0400]

# Equations
- $\varepsilon_{eng}$: engineering strain, held constant during a relaxation dwell (up to 0.03 for alloy 718 tests, 0.1 for sheet tests).[^R0451][^R0400]
- $\sigma_{\text{final}}/\sigma_{\text{initial}}$: fraction of stress remaining; the normalized loss is $1-\sigma_{\text{final}}/\sigma_{\text{initial}}$ (e.g. 27% for CP-Ti after 600 min).[^R0400]
- $s = 0.257$: scale factor applied to residual stresses from the hot forming simulation, with $\sigma_{\text{res}} = s\,\sigma_{\text{sim}}$ (symbol meanings as given in the notes).[^R0451]

# Practical guidance
- Use a higher forming temperature to reach a suitable relaxation rate for alloy 718, since the rate at 800 °C is quite low.[^R0451]
- Avoid assuming isothermal relaxation when predicting springback for non-isothermal hot forming parts; consider a method based on nodal temperature and strain.[^R0451][^R0451]
- Calibrate recovery parameters from long dwells (over about 1000 hours), where relaxation dominates.[^R0013]
- Keep cutting-induced stresses insignificant so that the measured elastic relaxation reflects the original residual stress.[^R0314]
- Low-energy pulses below about 4000 A·ms/mm² can restructure dislocations without changing grain morphology.[^R0363]

# Related concepts

- [springback](/springback_residual/springback.md)
- [residual stress](/springback_residual/residual-stress.md)
- [creep](/rate_temperature/creep.md)
- [recovery](/hardening_microstructure/recovery.md)
- [elastic follow-up](/rate_temperature/elastic-follow-up.md)
- [superposition principle for residual stress](/testing_characterisation/superposition-principle-for-residual-stress.md)
- [electro-plastic effect](/rate_temperature/electro-plastic-effect.md)
- [dislocation](/hardening_microstructure/dislocation.md)
- [holding-time dependency of springback](/springback_residual/holding-time-dependency-of-springback.md)
- [hot forming](/plasticity/hot-forming.md)
- [dynamic strain aging](/rate_temperature/dynamic-strain-aging.md)

[^R0013]: Microstructure-informed, predictive crystal plasticity finite element model of fatigue-dwells (2020), p. 12, 18, 20
[^R0314]: Measuring Inaccessible Residual Stresses Using Multiple Methods and Superposition (2011), p. 2, 3, 7
[^R0363]: High Voltage, High Hopes: A Cautionary Tale of Through-Thickness Electroplastic for Springback Reduction (2025), p. 5, 6, 7
[^R0400]: Time-Dependent Springback of Various Sheet Metals: An Experimental Study (2020), p. 3, 7
[^R0451]: Springback prediction and validation in hot forming of a double-curved component in alloy 718 (2021), p. 7, 14, 15, 16, 17
