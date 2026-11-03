---
type: Operation
title: numerical integration in triangles
description: Quadrature formulas on the reference triangle with optimal weights and points for one, three, or six integration points.
tags: []
sources:
- id: R0582
  resource: /references/R0582.md
  title: 'Chapter 4: typical finite elements - in Metal Forming Analysis (R.H. Wagoner, J.-L. Chenot)'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Quadrature formulas on the reference triangle with optimal weights and points for one, three, or six integration points.

# Key facts

- A one-point triangle rule uses weight 0.5 at the centroid, and a three-point rule uses weight 1/6 at permuted positions with p=2/3, q=r=1/6.[^R0582]

# Equations

- $I(f)=\int_{\Omega^0} f(p,q,r)\,dp\,dq\cong\sum_{k=1}^{n_Q} h_k f(p_k,q_k,r_k)$ — Approximate integral over the reference triangle as weighted sum of function values at n_Q integration points with weights h_k.[^R0582]

# Related concepts

- [six-node quadratic triangular element](/process_design_simulation/six-node-quadratic-triangular-element.md)

[^R0582]: Chapter 4: typical finite elements - in Metal Forming Analysis (R.H. Wagoner, J.-L. Chenot) (2001), p. 5, 6
