---
type: Phenomenon
title: slip
description: Slip is crystallographic shear by dislocation motion on slip planes, dominant in BCC and FCC metals and a precursor to fatigue crack nucleation.
tags:
- slip
- dislocation
- crystal plasticity
- fatigue
- fcc
- bcc
sources:
- id: R0005
  resource: /references/R0005.md
  title: On the Origin of Plasticity-Induced Microstructure Change under Sliding Contacts
- id: R0043
  resource: /references/R0043.md
  title: Development of a Generalized Yield Surface for Isotropic, Pressure-Insensitive Metal Plasticity With Differing Tension, Compression, and Shear Yield Strengths
- id: R0407
  resource: /references/R0407.md
  title: Multiscale Modelling in Sheet Metal Forming (ed. D. Banabic)
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Slip is plastic deformation by dislocation motion on crystallographic planes, producing crystallographic shear. It is the dominant deformation mechanism in BCC and FCC metals because of their large number of available slip systems. Together with twinning, slip produces plastic flow and texture evolution in grains. In FCC crystalline materials it is treated as the key mechanistic precursor for fatigue crack nucleation.[^R0005][^R0043][^R0407]

# Key facts

### Occurrence and slip systems
- BCC and FCC materials tend to deform by slip because they have a large number of available slip systems.[^R0043]
- Plastic deformation and texture evolution in CP-FEM result from activation of deformation mechanisms such as slip and twinning, with a power law often relating resolved shear stress to shear rate.[^R0407]

### Stress sensitivity
- Unlike twinning, slip is not sensitive to the sign of the applied stress.[^R0043]

### Localization and fatigue
- Total slip, computed from slip directions and strain on the slip systems, is highly localized near the contact, especially at the leading edge.[^R0005]
- Slip is treated as the key mechanistic precursor for fatigue crack nucleation in FCC crystalline materials; large contacts give large plastic slip, which may indicate failure.[^R0005]

# Equations
- Total slip over three slip systems: $\Gamma=\sum_{\alpha=1}^{3}\left|s^{(\alpha)}_i\epsilon_{ij}n^{(\alpha)}_j\right|$, where $\Gamma$ is total slip, $\alpha$ indexes the slip system, $s^{(\alpha)}_i$ is the slip direction, $n^{(\alpha)}_j$ is the slip plane normal, and $\epsilon_{ij}$ is the strain tensor.[^R0005]

# Practical guidance
- Large contacts produce large plastic slip, which may indicate failure; slip localization near the leading edge of the contact should be considered.[^R0005]

# Related concepts

- [sliding contact](/tribology/sliding-contact.md)
- [pile-up](/hardening_microstructure/pile-up.md)
- [twinning](/hardening_microstructure/twinning.md)
- [crystal plasticity finite element method](/process_design_simulation/crystal-plasticity-finite-element-method.md)

[^R0005]: On the Origin of Plasticity-Induced Microstructure Change under Sliding Contacts (2022), p. 16, 17
[^R0043]: Development of a Generalized Yield Surface for Isotropic, Pressure-Insensitive Metal Plasticity With Differing Tension, Compression, and Shear Yield Strengths (2020), p. 31, 32
[^R0407]: Multiscale Modelling in Sheet Metal Forming (ed. D. Banabic) (2016), p. 99
