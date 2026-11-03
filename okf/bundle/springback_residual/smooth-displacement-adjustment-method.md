---
type: Operation
title: smooth displacement adjustment method
description: Extension of the displacement adjustment method that fits the discrete shape modification field with a smooth polynomial function so it can be applied to any mesh or CAD geometry.
tags: []
sources:
- id: R0091
  resource: /references/R0091.md
  title: The development of a finite elements based springback compensation tool for sheet metal products
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Extension of the displacement adjustment method that fits the discrete shape modification field with a smooth polynomial function so it can be applied to any mesh or CAD geometry.

# Key facts

- The discrete shape modification field is approximated by a smooth analytical polynomial function, allowing application to tool meshes and CAD geometry.[^R0091]
- In this study the SDA method gave about 71% effectivity on the industrial part with overbending factor 250%, slightly better than SCO (64%).[^R0091]
- Polynomial approximation filters out detail in the shape modification field; higher-order polynomials cause numerical instabilities.[^R0091]

# Equations

- $\min \|\Phi - \Psi\|_{L2}^2$ — Fit a smooth modification function Psi to the discrete field Phi by minimising the L2 norm difference[^R0091]
- $\Psi(x,y,z)=\sum_{k=1}^{k_{max}} a_k\,\theta_k(x,y,z),\quad \theta_k = f_k(x)g_k(y)h_k(z)$ — Smooth modification function as weighted sum of polynomial basis functions with coefficients a_k and exponents f_k,g_k,h_k[^R0091]

# Related concepts

- [displacement adjustment method](/springback_residual/displacement-adjustment-method.md)
- [surface controlled overbending](/springback_residual/surface-controlled-overbending.md)

[^R0091]: The development of a finite elements based springback compensation tool for sheet metal products (2005), p. 4, 11, 13
