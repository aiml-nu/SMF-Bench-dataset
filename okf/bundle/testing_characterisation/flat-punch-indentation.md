---
type: Operation
title: flat punch indentation
description: Incipient indentation of an anisotropic half-plane by a rigid, frictionless flat-ended punch; the slip line solution gives a universal indentation pressure formula from yield contour geometry.
tags: []
sources:
- id: R0117
  resource: /references/R0117.md
  title: Plane strain slip line theory for anisotropic rigid/plastic materials
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Incipient indentation of an anisotropic half-plane by a rigid, frictionless flat-ended punch; the slip line solution gives a universal indentation pressure formula from yield contour geometry.

# Key facts

- The indentation pressure for yield to the left of the punch equals 3(sigma_x - sigma_y)theta - 3 times sigma_x... expressed with the arc length from Q to R measured around the bottom of the yield contour, and the smaller of the top or bottom arc lengths governs.[^R0117]
- For a yield contour symmetric under stress reversal, indentation pressure equals twice the shear strength at orientation theta = pi/4 plus half the circumferential arc length around the yield contour.[^R0117]
- The slip line solution is an upper bound on indentation pressure, and the lower of the two candidate pressures is chosen.[^R0117]

# Equations

- $p = 2\tau_{\pi/4} + \tfrac{1}{2}\,\Delta l$ — Indentation pressure for a stress-reversal-symmetric yield contour: tau at pi/4 orientation is shear strength and Delta l is the arc length around the yield contour from Q to R[^R0117]
- $p = (2+\pi)k$ — Isotropic limit of the indentation pressure, where k is the shear yield stress[^R0117]

# Related concepts

- [slip line theory](/process_design_simulation/slip-line-theory.md)
- [yield criterion](/plasticity/yield-criterion.md)
- [anisotropy](/plasticity/anisotropy.md)

[^R0117]: Plane strain slip line theory for anisotropic rigid/plastic materials (1973), p. 8, 9
