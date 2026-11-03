---
type: Model
title: combined hardening
description: Combined hardening describes a material whose yield surface both expands isotropically and translates kinematically (back stress), capturing Bauschinger-type effects under reverse loading.
tags:
- hardening
- kinematic hardening
- isotropic hardening
- back stress
- bauschinger effect
- chaboche model
sources:
- id: R0277
  resource: /references/R0277.md
  title: Parameter Identification and Modeling of Hardening to Preserve Identical Predictions under Monotonic Loading
- id: R0389
  resource: /references/R0389.md
  title: Analysis of Wrinkling in Deep Drawing Processes
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Combined hardening is a model in which the yield surface both expands isotropically and translates kinematically through a back stress. It is used to describe Bauschinger-type effects under reverse loading [^R0277][^R0389]. In the thesis it is modelled with the Chaboche-Ziegler law [^R0389].

# Key facts
- The material hardens both isotropically and kinematically, with kinematic hardening dominant [^R0389].
- Reported final kinematic (back-stress) parameters include Cx1,2=90/6, Xsat1,2=199/125 MPa, X0=167 MPa and Ssat=566 MPa [^R0277].
- Additional self-compensation parameters reported alongside these are CSD=2.85, Cp=0.7, np=890 and f=r=0.8 [^R0277].
- When parameters are identified so that monotonic loading is described identically, isotropic and advanced hardening models give consistent predictions; this matters because industrial processes mostly involve monotonic paths [^R0277].

# Equations
- Chaboche-Ziegler back stress rate: $d\alpha = C\frac{1}{\sigma}(\sigma-\alpha)d\epsilon^p-\gamma\alpha\, d\epsilon^p$ [^R0389], where $\alpha$ is the back stress, $\sigma$ the flow stress, $d\epsilon^p$ the plastic strain increment, and $C$ and $\gamma$ are nonlinear kinematic constants [^R0389].

# Practical guidance
- Identify parameters so that monotonic loading is described identically across isotropic and advanced models when the process is mostly monotonic [^R0277].

# Related concepts

- [isotropic hardening](/hardening_microstructure/isotropic-hardening.md)
- [kinematic hardening](/hardening_microstructure/kinematic-hardening.md)
- [self-compensated model](/hardening_microstructure/self-compensated-model.md)
- [parameter identification](/testing_characterisation/parameter-identification.md)

[^R0277]: Parameter Identification and Modeling of Hardening to Preserve Identical Predictions under Monotonic Loading (2022), p. 6
[^R0389]: Analysis of Wrinkling in Deep Drawing Processes (2019), p. 18, 19
