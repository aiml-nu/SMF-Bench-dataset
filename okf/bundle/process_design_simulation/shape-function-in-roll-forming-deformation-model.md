---
type: Model
title: shape function in roll forming deformation model
description: Energy-method based model describing the 3-D deformed curved surface of strip between two roll stands using a normalized shape function S(X).
tags: []
sources:
- id: R0491
  resource: /references/R0491.md
  title: Roll Forming Handbook
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Energy-method based model describing the 3-D deformed curved surface of strip between two roll stands using a normalized shape function S(X).

# Key facts

- The shape function S(X) changes from 0 to 1 as X moves from the entry roll stand to the exit roll stand, describing spatial flow lines of strip elements.[^R0491]
- When the exponent n is small, S(X) rises gradually; when n is large, S(X) stays near zero then rises sharply just before the next roll stand.[^R0491]
- The exponent n is chosen by the energy method so that the total power of deformation dissipated in the strip is minimum.[^R0491]

# Equations

- $S(X)=\sin\left[\frac{\pi}{2}\left(\frac{X^*}{L}\right)^n\right],\quad X^*=X-X_1,\quad L=X_2-X_1$ — Shape function; X* is position measured from stand i, L is inter-stand distance, n is shape parameter[^R0491]
- $X=X(x,y),\; Y=Y_1(y)+[Y_2(y)-Y_1(y)]\cdot S(X),\; Z=Z_1(y)+[Z_2(y)-Z_1(y)]\cdot S(X)$ — Deformed curved surface of strip between stands; Y1,Z1 are profile of stand i and Y2,Z2 profile of stand i+1 projected to Y-Z plane[^R0491]

# Related concepts

- [power of deformation](/process_design_simulation/power-of-deformation.md)
- [energy method](/process_design_simulation/energy-method.md)

[^R0491]: Roll Forming Handbook (2005), p. 160, 161, 164
