---
type: Test Method
title: taylor solid cylinder impact test
description: Test in which a cylinder is fired onto a rigid target and the change in length gives an average dynamic yield strength.
tags: []
sources:
- id: R0374
  resource: /references/R0374.md
  title: High strain rate properties of metals and alloys
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Test in which a cylinder is fired onto a rigid target and the change in length gives an average dynamic yield strength.

# Key facts

- The average dynamic yield strength is estimated from the change in length of the cylinder after impact onto a rigid target, with the flow stress given by sigma = rho v^2/2 times the length ratio term.[^R0374]
- Strain rates in the Taylor test span those measured with the split Hopkinson pressure bar.[^R0374]

# Equations

- $\sigma = \frac{\rho_c v_c^2}{2}\frac{L-X}{L-L_1}\ln(L/X)^{-1}$ — Average dynamic flow stress from Taylor impact: rho_c material density, v_c impact velocity, L original length, X undeformed length, L_1 final length.[^R0374]

# Related concepts

- [split hopkinson pressure bar](/testing_characterisation/split-hopkinson-pressure-bar.md)
- [dynamic yield strength](/testing_characterisation/dynamic-yield-strength.md)

[^R0374]: High strain rate properties of metals and alloys (2008), p. 4
