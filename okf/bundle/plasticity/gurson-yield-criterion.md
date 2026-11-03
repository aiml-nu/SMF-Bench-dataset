---
type: Model
title: gurson yield criterion
description: Pressure-dependent yield condition for porous metals based on spherical cavity analysis, with porosity as internal variable.
tags: []
sources:
- id: R0104
  resource: /references/R0104.md
  title: 'Mechanics of Materials: Plasticity'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Pressure-dependent yield condition for porous metals based on spherical cavity analysis, with porosity as internal variable.

# Key facts

- Gurson's yield condition for porous metals was derived from rigid-perfectly plastic analysis of spherically symmetric deformation around a spherical cavity.[^R0104]
- Porosity evolves as the volume fraction change rate equals (1 minus porosity) times the trace of plastic strain rate.[^R0104]
- Tvergaard added two parameters to the Gurson criterion to improve agreement with experiments.[^R0104]

# Equations

- $f=J_2+\frac{2}{3}u Y_0^2\cosh\left(\frac{I_1}{2Y_0}\right)-(1+u^2)\frac{Y_0^2}{3}=0$ — Gurson yield condition; u porosity, Y0 tensile yield stress of matrix[^R0104]
- $\dot{u}=(1-u)\,\mathrm{tr}\,D^p$ — rate of change of porosity from plastic volumetric strain[^R0104]

# Related concepts

- [porosity](/quality_defects/porosity.md)
- [drucker-prager yield criterion](/plasticity/drucker-prager-yield-criterion.md)
- [associated flow rule](/plasticity/associated-flow-rule.md)

[^R0104]: Mechanics of Materials: Plasticity (2016), p. 8, 9
