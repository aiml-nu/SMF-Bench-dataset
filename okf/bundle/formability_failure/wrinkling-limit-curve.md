---
type: Model
title: wrinkling limit curve
description: A boundary curve, in principal strain or stress space, separating safe deformation or stress states from those prone to the onset of wrinkling.
tags:
- wrinkling
- forming limit
- principal strain
- stress state
- sheet metal
- bifurcation
sources:
- id: R0384
  resource: /references/R0384.md
  title: Parametric Study of Dynamic Wrinkling in a Thin Sheet on Elastic Foundation
- id: R0386
  resource: /references/R0386.md
  title: Determination of the Wrinkling Limit Curve in Sheet Metal
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
The wrinkling limit curve (WLC) defines the onset of wrinkling and bounds the safe sheet forming zone in principal strain space [^R0386]. It is also presented as a curve in principal stress space, derived from functional and bifurcation criteria proposed by Hutchinson [^R0384]. Its position depends on the stress state induced in the sheet [^R0386].

# Key facts

### Dependence on stress state
- The WLC position in principal strain space depends on the induced stress state; for AA1050-O 1.5 mm, tensile (YBT), shear (ST) and uniaxial compression (UCT) states gave different WLCs [^R0386].
- Wrinkling in principal stress space is commonly shown as a WLC derived with functional and bifurcation criteria of Hutchinson [^R0384].

### Curve shapes for AA1050-O 1.5 mm
- Tensile WLC is approximately epsilon1 = -1.06 epsilon2 [^R0386].
- Shear WLC is approximately epsilon1 = -1.07 epsilon2 [^R0386].
- Compressive WLC is a second-degree polynomial epsilon1 = -45.26 epsilon2^2 - 0.9 epsilon2 [^R0386].
- In the compressive UCT WLC the slope becomes more compressive as the strain ratio moves away from -1, so the slope decreases continuously [^R0386].

### Energy-based criterion
- Strain energy approaches find the critical condition by equating the strain energy of an assumed wrinkling pattern to the work done by external forces [^R0384].
- Equilibrium is stable if the work exceeds the strain energy and unstable if the work is less than the strain energy [^R0384].

# Equations
- Tensile-state WLC for AA1050-O 1.5 mm: $\varepsilon_1 = -1.06\,\varepsilon_2$, where $\varepsilon_1$ is the major and $\varepsilon_2$ the minor in-plane principal strain [^R0386].
- Uniaxial compression WLC (second-degree fit) for AA1050-O 1.5 mm: $\varepsilon_1 = -45.26\,\varepsilon_2^{2} - 0.9\,\varepsilon_2$, with the same strain meanings [^R0386].

# Practical guidance
- Use the WLC appropriate to the actual stress state, since curves differ between tensile, shear and compressive states [^R0386].

# Related concepts

- [wrinkling](/quality_defects/wrinkling.md)
- [formability](/formability_failure/formability.md)
- [yoshida buckling test](/testing_characterisation/yoshida-buckling-test.md)
- [shear test](/testing_characterisation/shear-test.md)
- [uniaxial compression test](/testing_characterisation/uniaxial-compression-test.md)
- [strain ratio beta](/formability_failure/strain-ratio-beta.md)

[^R0384]: Parametric Study of Dynamic Wrinkling in a Thin Sheet on Elastic Foundation (2012), p. 2
[^R0386]: Determination of the Wrinkling Limit Curve in Sheet Metal (2023), p. 1, 2, 9
