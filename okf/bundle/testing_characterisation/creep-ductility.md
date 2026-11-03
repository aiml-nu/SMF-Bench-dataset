---
type: Property
title: creep ductility
description: Creep strain at failure, measured either from axial elongation or from reduction of area; reduction-of-area values are typically higher.
tags: []
sources:
- id: R0100
  resource: /references/R0100.md
  title: Yield Surface Identification of Functional Materials and Its Evolution Reflecting Deformation History under Complex Loadings
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Creep strain at failure, measured either from axial elongation or from reduction of area; reduction-of-area values are typically higher.

# Key facts

- Creep ductility from reduction of area is localised in the failure region and usually gives higher values than the axial elongation method.[^R0100]

# Equations

- $\varepsilon_f^{eng|axial} = \frac{\Delta_f - \Delta_{load}}{l_0} = \frac{\Delta_c}{l_0}$ — Axial creep ductility: total displacement at failure minus loading displacement, divided by initial gauge length; equals creep displacement over gauge length.[^R0100]
- $\varepsilon_f^{eng|ROA} = \frac{A_0 - A_f}{A_0} - \varepsilon_{p,load}^{eng}$ — Creep ductility from reduction of area: fractional area reduction at failure minus axial plastic strain at end of loading; A_0 initial area, A_f final area.[^R0100]
- $\varepsilon_{true} = \ln(1+\varepsilon_{eng})$ — Converts engineering strain to true strain.[^R0100]
- $\sigma_{true} = \sigma_{eng}(1+\varepsilon_{eng})$ — Converts engineering stress to true stress using engineering strain.[^R0100]

# Related concepts

- [pre-straining](/hardening_microstructure/pre-straining.md)
- [plastic deformation](/plasticity/plastic-deformation.md)

[^R0100]: Yield Surface Identification of Functional Materials and Its Evolution Reflecting Deformation History under Complex Loadings (2025), p. 64
