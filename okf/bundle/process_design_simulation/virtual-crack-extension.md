---
type: Operation
title: virtual crack extension
description: Fictitious small crack advance used to evaluate the energy release rate in a finite element model without changing the actual crack-tip stress and strain fields.
tags: []
sources:
- id: R0280
  resource: /references/R0280.md
  title: Numerical Aspects of the Path-Dependence of the J-Integral in Incremental Plasticity
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Fictitious small crack advance used to evaluate the energy release rate in a finite element model without changing the actual crack-tip stress and strain fields.

# Key facts

- The crack extension is virtual: it does not change the stress and strain fields at the crack tip.[^R0280]
- The common J1 component is obtained only when the crack shift is in the x1 direction, perpendicular to the crack plane normal and the crack front tangent; a shift in x2 gives J2.[^R0280]
- For a crack front on an external surface, the virtual crack extension must lie in the plane of that surface.[^R0280]

# Related concepts

- [J-integral](/formability_failure/j-integral.md)
- [domain integral method](/process_design_simulation/domain-integral-method.md)

[^R0280]: Numerical Aspects of the Path-Dependence of the J-Integral in Incremental Plasticity (2001), p. 8, 15
