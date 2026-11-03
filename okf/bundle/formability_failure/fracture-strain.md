---
type: Property
title: fracture strain
description: The limiting local strain at which ductile fracture terminates stretching of a sheet, which for annealed soft materials is roughly constant in the largest principal strain.
tags:
- fracture strain
- ductility
- forming limit
- necking
- strain measurement
- hydrostatic pressure
sources:
- id: R0332
  resource: /references/R0332.md
  title: Plastic Instability and Fracture in Sheets Stretched over Rigid Punches
- id: R0509
  resource: /references/R0509.md
  title: Uncertainty quantification for conical hole expansion test of DP800 sheet metal
- id: R0550
  resource: /references/R0550.md
  title: Tube and Sheet Metal Forming Processes and Applications (ed. G. Centeno)
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Fracture strain is the limiting local strain at which ductile fracture terminates stretching when localized necking is suppressed. For several annealed materials it is approximately constant in the algebraically largest principal strain. It can only be determined from measurements on the material in question, and its value depends on microstructure and processing history.

# Key facts

### Behaviour across strain paths
- A fracture criterion for several annealed materials is an approximately constant value of the algebraically largest principal strain at failure.[^R0332]
- For the soft annealed materials tested (aluminum, brass, copper, steel), the radial fracture strain was nearly constant at about 0.4 across different circumferential-to-radial strain ratios.[^R0332]
- Fracture strain rises with superimposed hydrostatic pressure because the minimum cross-section at fracture decreases with pressure.[^R0550]

### Material and processing dependence
- Fracturing is closely related to details of microstructure and processing history.[^R0332]
- Hard brass and hard copper fractured at lower radial strain, attributed to fracture centers enlarged by prior cold work along the fiber structure.[^R0332]

### Measurement
- Fracture strain can only be known from measurements on the material in question, typically from hydraulic bulge and punch-stretching tests.[^R0332]
- Critical fracture strain for uniaxial tension was assumed normally distributed as N(0.56, 0.006) to represent measurement variation in DIC strain.[^R0509]
- Measured maximum effective strain before fracture depends on DIC correlation parameter settings, which affects the determined fracture strain.[^R0509]

# Equations
- Constant-largest-principal-strain criterion: $\varepsilon_{1,f} \approx \text{const}$, where $\varepsilon_{1,f}$ is the algebraically largest principal strain at fracture.[^R0332]
- Radial fracture strain for soft annealed materials: $\varepsilon_{r,f} \approx 0.4$, where $\varepsilon_{r,f}$ is the major (radial) strain at fracture.[^R0332]

# Practical guidance
- Determine fracture strain from measurements on the specific material, typically via hydraulic bulge and punch-stretching tests.[^R0332]
- Control DIC correlation parameter settings, since they change the measured maximum effective strain before fracture.[^R0509]

# Related concepts

- [ductile fracture](/formability_failure/ductile-fracture.md)
- [strain distribution](/formability_failure/strain-distribution.md)
- [plastic anisotropy](/plasticity/plastic-anisotropy.md)
- [punch stretching](/formability_failure/punch-stretching.md)
- [digital image correlation](/testing_characterisation/digital-image-correlation.md)
- [uncoupled ductile fracture model](/formability_failure/uncoupled-ductile-fracture-model.md)
- [uncertainty quantification](/process_design_simulation/uncertainty-quantification.md)
- [superimposed hydrostatic pressure](/formability_failure/superimposed-hydrostatic-pressure.md)

[^R0332]: Plastic Instability and Fracture in Sheets Stretched over Rigid Punches (1961), p. 3, 44, 47, 53, 59, 60, 62
[^R0509]: Uncertainty quantification for conical hole expansion test of DP800 sheet metal (2024), p. 8
[^R0550]: Tube and Sheet Metal Forming Processes and Applications (ed. G. Centeno) (2022), p. 108
