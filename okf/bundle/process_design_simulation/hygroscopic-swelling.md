---
type: Phenomenon
title: hygroscopic swelling
description: Internal strain in a material or shell caused by changes in moisture concentration, modelled as a swelling coefficient times the difference from a strain-free reference concentration.
tags:
- hygroscopic swelling
- moisture
- internal strain
- swelling coefficient
- diffusion
- shell
sources:
- id: R0077
  resource: /references/R0077.md
  title: Structural Mechanics Module User's Guide
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Hygroscopic swelling is an internal strain produced by changes in moisture content, in which materials absorb moisture by diffusion and change volume. The strain is computed from the moisture concentration relative to a strain-free reference concentration. In shells it is driven by the mid-surface concentration, and the absorbed fluid mass can also contribute to dynamic and mass-related behaviour.[^R0077]

# Key facts

### Definition and modelling
- Moisture absorption by diffusion can cause volume changes, and this effect is modelled by the Hygroscopic Swelling subnode.[^R0077]
- Hygroscopic swelling is an internal strain caused by changes in moisture content, coupled to transport of diluted species interfaces.[^R0077]
- In truss elements it is an internal strain caused by changes in moisture content, assumed uniform over the cross section at constant temperature.[^R0077]
- The strain reference concentration is the concentration at which no strain due to hygroscopic swelling occurs.[^R0077]

### Shell behaviour
- The mid-surface concentration controls the membrane part of hygroscopic swelling, and the concentration is assumed to vary linearly through the shell thickness.[^R0077]

### Default values
- The default user-defined coefficient of hygroscopic swelling is 1.5e-4 m3/kg.[^R0077]
- The coefficient can be isotropic, diagonal or symmetric tensor.[^R0077]
- The default molar mass used for a molar concentration is 0.018 kg/mol, the molar mass of water.[^R0077]

### Mass effects
- Moisture diffusion also adds to mass density, which can be included in dynamic and mass-proportional loads.[^R0077]
- When included as added mass, the absorbed fluid mass contributes to dynamic analyses, mass-proportional loads and mass properties.[^R0077]
- The moisture mass is included as added mass in dynamic analyses by default.[^R0077]

# Equations
- Hygroscopic swelling strain: $\varepsilon_{hs}=\beta_h\,(c_{mo}-c_{mo,ref})$[^R0077], where $\varepsilon_{hs}$ is the hygroscopic strain, $\beta_h$ the coefficient of hygroscopic swelling (default 1.5e-4 m3/kg), $c_{mo}$ the moisture concentration, and $c_{mo,ref}$ the strain-free reference concentration.[^R0077]

# Practical guidance
- Set the reference concentration to the concentration at which no swelling strain should occur, since strain is measured relative to it.[^R0077]

# Related concepts

- [thermal expansion](/rate_temperature/thermal-expansion.md)
- [thermal expansion load](/process_design_simulation/thermal-expansion-load.md)
- [shell stress and force computation](/process_design_simulation/shell-stress-and-force-computation.md)
- [initial stress and strain](/process_design_simulation/initial-stress-and-strain.md)

[^R0077]: Structural Mechanics Module User's Guide (2017), p. 77, 475, 476, 626, 627, 807, 856, 857
