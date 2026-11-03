---
type: Phenomenon
title: shrink flanging
description: Shrink flanging is the circumferential compression of a sheet flange, which can cause wrinkling or buckling when metal is drawn in.
tags:
- shrink flanging
- flanging
- wrinkling
- buckling
- critical strain
- sheet metal forming
sources:
- id: R0456
  resource: /references/R0456.md
  title: Drawbead Forces in Sheet Metal Forming
- id: R0486
  resource: /references/R0486.md
  title: 'Aluminium Automotive Manual - Manufacturing: 3 Forming'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Shrink flanging is the circumferential compression of a flange, in which metal is drawn into the flange. This compression can produce wrinkles or flange buckling. It occurs on concave edges, which are prone to wrinkling.

# Key facts
- Shrink flanges are prone to wrinkling, and a critical strain limit governs this behaviour [^R0486]
- The critical strain limit depends on the panel radius, the flange angle (usually 90 degrees), the Hollomon parameters K and n, and the elastic modulus and Poisson's ratio [^R0486]
- Flange shrink flanging resistance in aluminum and copper decreases with increasing r value [^R0456]
- In prestrained sheet, the flange deforms mainly by localized plastic deformation at elliptic corners and by rigid-body displacement elsewhere, unlike virgin sheet [^R0456]

# Equations
- Critical strain limit for shrink flanging: a limit expressed in terms of panel radius, flange angle (usually $90^\circ$), Hollomon strength coefficient $K$, Hollomon strain hardening exponent $n$, elastic modulus $E$ and Poisson's ratio $\nu$ [^R0486]

# Practical guidance
- Check the critical strain limit for shrink flanges, since they are prone to wrinkling [^R0486]

# Related concepts

- [wrinkling](/quality_defects/wrinkling.md)
- [r-value](/plasticity/r-value.md)
- [draw-in](/process_design_simulation/draw-in.md)

[^R0456]: Drawbead Forces in Sheet Metal Forming (1978), p. 37, 53
[^R0486]: Aluminium Automotive Manual - Manufacturing: 3 Forming (2002), p. 11
