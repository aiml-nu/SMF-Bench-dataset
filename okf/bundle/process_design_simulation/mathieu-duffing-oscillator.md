---
type: Model
title: mathieu-duffing oscillator
description: Single degree of freedom nonlinear oscillator with parametric and cubic terms used as the reduced model of a wrinkling sheet.
tags: []
sources:
- id: R0384
  resource: /references/R0384.md
  title: Parametric Study of Dynamic Wrinkling in a Thin Sheet on Elastic Foundation
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Single degree of freedom nonlinear oscillator with parametric and cubic terms used as the reduced model of a wrinkling sheet.

# Key facts

- A thin sheet on a Winkler foundation, with hinged ends and a single assumed wrinkle mode, reduces to a parametrically excited Duffing type oscillator with linear and cubic stiffness and a time-varying linear term.[^R0384]
- The wide slab with two free edges and two simply supported edges deforms cylindrically, so its bending behaves like a beam (lateral strip) on a Winkler foundation.[^R0384]

# Equations

- $\rho h \frac{\partial^2 w}{\partial t^2}+D\frac{\partial^4 w}{\partial x^4}+K_f w-N(t)\frac{\partial^2 w}{\partial x^2}=0$ — Beam-like equation of motion of the sheet on an elastic foundation; w transverse deflection, rho density, h thickness, D flexural rigidity, Kf foundation stiffness, N(t) in-plane membrane force per unit width. Damping and nonlinear terms as in source (partially garbled).[^R0384]

# Related concepts

- [parametric resonance](/rate_temperature/parametric-resonance.md)
- [multi-time-scales method](/process_design_simulation/multi-time-scales-method.md)
- [dynamic wrinkling](/formability_failure/dynamic-wrinkling.md)

[^R0384]: Parametric Study of Dynamic Wrinkling in a Thin Sheet on Elastic Foundation (2012), p. 3, 4, 10
