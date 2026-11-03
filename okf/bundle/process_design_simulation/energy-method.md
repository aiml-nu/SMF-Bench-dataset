---
type: Model
title: energy method
description: The energy method predicts wrinkling onset by equating bending energy and membrane work (or comparing primary and secondary path energies) to find a critical buckling stress or onset condition.
tags:
- wrinkling
- energy method
- buckling
- critical stress
- sheet metal forming
- tube drawing
aliases:
- energy methods
sources:
- id: R0385
  resource: /references/R0385.md
  title: Analysis of Side-Wall Wrinkling in Deep Drawing Processes
- id: R0386
  resource: /references/R0386.md
  title: Determination of the Wrinkling Limit Curve in Sheet Metal
- id: R0388
  resource: /references/R0388.md
  title: Analytical model for the prediction of wrinkling of rear pressure bulkheads
- id: R0491
  resource: /references/R0491.md
  title: Roll Forming Handbook
- id: R0574
  resource: /references/R0574.md
  title: Preface to the first edition - in Mechanics of Sheet Metal Forming, 2nd ed. (Z. Marciniak, J.L. Duncan, S.J. Hu)
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
The energy method is an analytical approach to wrinkling and buckling onset in sheet metal forming. It compares internal bending energy with the work of in-plane membrane forces, or compares deformation energy along primary and secondary paths, to find the critical state. A presumed deflection shape is often used, with its parameters adjusted to minimise total deformation power. Some tube drawing and other forming models also use energy-based formulations.

# Key facts

### Critical buckling criterion
- Critical buckling occurs when internal bending energy of the buckled plate equals the work of in-plane forces; the plate is stable when internal energy exceeds membrane work [^R0388]
- Wang et al. equated the external work of membrane forces to bending energy to compute the critical buckling stress [^R0385]
- Wrinkling is expected when the applied compressive stress exceeds the critical buckling stress [^R0385]

### Wrinkling onset via path energy ratio
- In the energy method, onset of wrinkling occurs when the wrinkling factor, the ratio of energy along primary and secondary paths, is equal to or greater than one [^R0386]

### Presumed deflection shape
- The circular plate deflection is presumed as a sine-series shape with m wrinkles around the perimeter and n wrinkles in the radial direction [^R0388]
- Wrinkling onset is found by scanning the inner wrinkled-region radius from 0 to 1 and taking the lowest deflection [^R0388]

### Optimisation of shape parameter
- Parameter n is searched numerically (for example with the simplex method) until total power of deformation reaches a minimum, which then defines the best deformed shape [^R0491]

### Applicability
- In uniaxial compression test (UCT) specimens the energy method appears as a force-displacement bifurcation point and is applicable only to uniaxial compression tests [^R0386]
- Energy methods are used in some of the models presented for tube drawing processes [^R0574]

# Equations
- Wrinkling criterion: $\sigma_{applied} > \sigma_{cr}$, where $\sigma_{applied}$ is the applied compressive stress and $\sigma_{cr}$ is the critical buckling stress [^R0385]
- Wrinkling factor onset: $\text{wrinkling factor} = E_{\text{primary}}/E_{\text{secondary}} \geq 1$, where $E_{\text{primary}}$ and $E_{\text{secondary}}$ are deformation energies along the primary and secondary paths [^R0386]
- Critical buckling condition: $\Delta U = \Delta T$, where $\Delta U$ is the change in internal (bending plus stretching) energy and $\Delta T$ is the work of in-plane membrane forces [^R0388]
- Presumed deflection shape: $w = w_0 \sin(m\theta)\sin\left(\frac{n\pi(r-r_a)}{r_r-r_a}\right)$, where $w_0$ is the amplitude, $m$ the number of wrinkles per perimeter, $n$ the number of radial wrinkles, $r_a$ the lower tool radius and $r_r$ the plate outer radius [^R0388]

# Practical guidance
- Use the criterion that wrinkling is expected when applied compressive stress exceeds the critical buckling stress [^R0385]
- Search the shape parameter n numerically until total deformation power is minimal to define the best deformed shape [^R0491]

# Related concepts

- [wrinkling](/quality_defects/wrinkling.md)
- [bifurcation theory](/formability_failure/bifurcation-theory.md)
- [uniaxial compression test](/testing_characterisation/uniaxial-compression-test.md)
- [bifurcation method](/process_design_simulation/bifurcation-method.md)
- [plate bending stiffness](/plasticity/plate-bending-stiffness.md)
- [shape function in roll forming deformation model](/process_design_simulation/shape-function-in-roll-forming-deformation-model.md)
- [power of deformation](/process_design_simulation/power-of-deformation.md)
- [tube drawing](/plasticity/tube-drawing.md)

[^R0385]: Analysis of Side-Wall Wrinkling in Deep Drawing Processes (2022), p. 1
[^R0386]: Determination of the Wrinkling Limit Curve in Sheet Metal (2023), p. 2, 5
[^R0388]: Analytical model for the prediction of wrinkling of rear pressure bulkheads (2014), p. 17, 18, 29
[^R0491]: Roll Forming Handbook (2005), p. 164, 165
[^R0574]: Preface to the first edition - in Mechanics of Sheet Metal Forming, 2nd ed. (Z. Marciniak, J.L. Duncan, S.J. Hu) (2002), p. 1
