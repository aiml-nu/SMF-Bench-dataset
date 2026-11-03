---
type: Property
title: offset yield strength
description: Offset yield strength is the stress at which a specified small permanent (plastic) strain, commonly 0.2%, is reached, used to define yield points.
tags:
- yield strength
- offset strain
- yield surface
- bauschinger test
- hardening
- plasticity
sources:
- id: R0067
  resource: /references/R0067.md
  title: Bauschinger effect during alternating deformation
- id: R0100
  resource: /references/R0100.md
  title: Yield Surface Identification of Functional Materials and Its Evolution Reflecting Deformation History under Complex Loadings
- id: R0364
  resource: /references/R0364.md
  title: Tensile and Fatigue Testing and Material Hardening Model Development for 508 LAS Base Metal and 316 SS Similar Metal Weld under In-air and PWR Primary Loop Water Conditions
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Offset yield strength is the stress at which a specified small permanent (plastic) strain is reached. It is used to define yield points instead of the elastic limit. The offset value is commonly 0.2%, although the notes also cite 0.05%, 0.1%, 0.005% and 0.01%.

# Key facts

### Definition and use
- Stress at which a specified permanent strain, commonly 0.2%, is reached; used to define yield in Bauschinger tests [^R0067][^R0100]
- Stress at which the plastic strain reaches a specified small offset value; used to define yield points for yield surface identification [^R0100]
- Yield limit defined by an offset plastic strain (0.05%, 0.1%, 0.2%) rather than the elastic limit, used as the starting point for hardening model fits [^R0364]

### Offset values used
- Yield surfaces in the thesis were determined for plastic offset strains of 0.005% and 0.01%, with the 0.01% offset used for comparison [^R0100]
- CP-Ti and CP-Cu yield surfaces were defined with 0.01% plastic offset strain, and CP-Cu was also checked at 0.005% [^R0100]
- Yield is commonly defined at a permanent offset strain of 0.2% in the Bauschinger tests reviewed [^R0067]
- Hardening parameters were estimated separately assuming the elastic limit, 0.05% offset strain, 0.1% offset strain and 0.2% offset strain as yield limit strain [^R0364]

### Yield point definition methods
- Yield point definitions reviewed include the designated offset strain method, the double secant method, the thermoelastic effect method and the K-S entropy approach [^R0100]

### Reported values
- Solid CP-Cu specimens show a 0.2% yield strength of 286 MPa and tensile strength of 297 MPa, versus 264 MPa and 274 MPa for thin-walled tubes [^R0100]

# Equations
- No equations given in the source notes.

# Practical guidance
- Choose the offset strain according to the intended use; the notes show 0.01% for yield surface identification and 0.2% as the common Bauschinger test definition, with hardening fits compared across 0.05%, 0.1% and 0.2% [^R0100][^R0067][^R0364]

# Related concepts

- [yield surface](/plasticity/yield-surface.md)
- [bauschinger parameter](/testing_characterisation/bauschinger-parameter.md)
- [single specimen sequential probing technique](/testing_characterisation/single-specimen-sequential-probing-technique.md)
- [single specimen method](/testing_characterisation/single-specimen-method.md)
- [tensile test](/testing_characterisation/tensile-test.md)
- [nonlinear kinematic hardening](/hardening_microstructure/nonlinear-kinematic-hardening.md)

[^R0067]: Bauschinger effect during alternating deformation (2022), p. 6, 8
[^R0100]: Yield Surface Identification of Functional Materials and Its Evolution Reflecting Deformation History under Complex Loadings (2025), p. 19, 20, 21, 23, 125, 132, 136
[^R0364]: Tensile and Fatigue Testing and Material Hardening Model Development for 508 LAS Base Metal and 316 SS Similar Metal Weld under In-air and PWR Primary Loop Water Conditions (2015), p. 109, 113, 115, 117
