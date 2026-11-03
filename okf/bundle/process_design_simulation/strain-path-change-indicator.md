---
type: Operation
title: strain path change indicator
description: Scalar indicator giving the cosine between a strain history tensor and the current strain increment, used to decide whether a strain path sensitive material model is needed.
tags:
- strain path change
- cosine indicator
- strain history
- anisotropy
- post-processing
- material modelling
sources:
- id: R0302
  resource: /references/R0302.md
  title: 'Strain path dependency in sheet metal: Experiments and models'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
The strain path change indicator is a scalar state variable that measures the cosine between a strain history tensor and the current strain increment. It quantifies how severe a strain path change is in a two-stage deformation. It is used to judge whether a process experiences strain path changes that require a strain path dependent material model [^R0302].

# Key facts

### Values and interpretation
- The indicator equals 1 for monotonic loading, -1 for reverse loading and 0 for an orthogonal strain path change [^R0302].
- The indicator ranges from -1 (reverse loading) through 0 (orthogonal) to 1 (monotonic loading) [^R0302].
- Indicator values between about -1 and 0.4 signal orthogonal or reverse path changes where a strain path sensitive model should be used; values near 1 suggest an isotropic model is accurate enough [^R0302].
- A value below 0.4 indicates that the traced strain path shows behaviour that a regular isotropic/kinematic model cannot predict; the memory constant used was c = 10 [^R0302].

### Computation and step-size independence
- The indicator is computed from a strain history tensor G that evolves with the strain increment minus c times the history scaled by the equivalent plastic strain [^R0302].
- This makes it step-size independent, unlike the increment-based cosine [^R0302].

### Detection of path changes
- A sharp strain path change is always detected, while a gradual change is detected only if the history is large enough [^R0302].
- For c = 10, DC06 tests gave minima of about -0.31 for a sharp change and -0.55 for a gradual change [^R0302].

### Relation to tool geometry
- The angle between strain increments is not equal to the tool angle; for example, a 90 degree sample rotation gives a 138 degree strain path change [^R0302].

### Use
- The indicator is intended as a post-processing tool to decide whether the simulated process requires a full strain path dependent material model [^R0302].

# Equations
- Cosine indicator between two sequential strain paths (Schmitt et al.): $\beta = \frac{\varepsilon_1 : \varepsilon_2}{\lVert\varepsilon_1\rVert\lVert\varepsilon_2\rVert}$, where $\varepsilon_1$ and $\varepsilon_2$ are the first and second stage strain tensors [^R0302].
- Strain history evolution: $\dot{G} = \dot{\varepsilon} - c\dot{\bar\varepsilon}_p G$, where $G$ is the strain history tensor, $\dot{\varepsilon}$ the strain increment, $\dot{\bar\varepsilon}_p$ the equivalent plastic strain rate and $c$ the memory constant controlling how much past strain contributes [^R0302].
- Strain path change indicator: $\chi = \frac{G : \dot{\varepsilon}}{\lVert G\rVert\lVert\dot{\varepsilon}\rVert}$, the cosine between strain history $G$ and the current strain increment [^R0302].
- Strain path change angle: $\cos\theta = \frac{\varepsilon_1 : \varepsilon_2}{\|\varepsilon_1\|\,\|\varepsilon_2\|}$, where $\theta$ is the angle between the first-stage strain vector $\varepsilon_1$ and the second-stage strain vector $\varepsilon_2$ [^R0302].

# Practical guidance
- Use values between about -1 and 0.4 to identify where a strain path sensitive model should be used; values near 1 indicate an isotropic model may be accurate enough [^R0302].
- Apply the indicator as a post-processing check on the simulated process to decide whether a full strain path dependent material model is required [^R0302].

# Related concepts

- [teodosiu and hu model](/hardening_microstructure/teodosiu-and-hu-model.md)
- [strain path dependency](/plasticity/strain-path-dependency.md)
- [levkovitch model](/hardening_microstructure/levkovitch-model.md)
- [cross die](/formability_failure/cross-die.md)

[^R0302]: Strain path dependency in sheet metal: Experiments and models (2009), p. 21, 22, 29, 115, 116, 117, 132
