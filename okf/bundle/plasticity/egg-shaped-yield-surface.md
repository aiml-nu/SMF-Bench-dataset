---
type: Model
title: egg-shaped yield surface
description: Yield surface model in which the surface is a hyper-egg whose symmetry axis is the backstress, obtained by distorting a von Mises hypersphere through a distorted stress.
tags: []
sources:
- id: R0097
  resource: /references/R0097.md
  title: A plasticity model with yield surface distortion for non proportional loading
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Yield surface model in which the surface is a hyper-egg whose symmetry axis is the backstress, obtained by distorting a von Mises hypersphere through a distorted stress.

# Key facts

- The proposed yield surface is egg-shaped with its symmetry axis along the backstress X, and depends on only one new material parameter, the kinematic hardening limit Xl.[^R0097]
- Sections of the egg by a hyperplane containing X are egg-shaped, while sections orthogonal to X are circles of radius R+y.[^R0097]
- The distortion is proportional to the ratio of the backstress norm to Xl and is maximal when the norm of X equals Xl, producing a locally flat zone that keeps the elastic domain convex.[^R0097]

# Equations

- $f(S,X,R)=\|S_d(S,X,R)-X\|-R-y$ — Yield function using the distorted stress S_d in place of the deviator S; R is isotropic hardening, y the initial yield stress, X the backstress.[^R0097]
- $S_d=S+\frac{S_o:S_o}{2X_l(R+y)}X$ — Distorted stress; S_o is the part of the deviator orthogonal to X, X_l the kinematic hardening limit.[^R0097]

# Related concepts

- [yield surface distortion](/plasticity/yield-surface-distortion.md)
- [back stress](/hardening_microstructure/back-stress.md)
- [kinematic hardening limit](/plasticity/kinematic-hardening-limit.md)
- [von mises yield criterion](/plasticity/von-mises-yield-criterion.md)

[^R0097]: A plasticity model with yield surface distortion for non proportional loading (2001), p. 1, 7, 8
