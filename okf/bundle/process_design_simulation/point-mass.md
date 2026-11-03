---
type: Property
title: point mass
description: Discrete mass or mass moment of inertia concentrated at a point, optionally with mass-proportional damping.
tags: []
sources:
- id: R0077
  resource: /references/R0077.md
  title: Structural Mechanics Module User's Guide
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Discrete mass or mass moment of inertia concentrated at a point, optionally with mass-proportional damping.

# Key facts

- A point mass is defined by a mass m and either an isotropic mass moment of inertia or a diagonal or symmetric inertia tensor.[^R0077]
- Mass-proportional Rayleigh damping is added through a point mass damping subnode with parameter alpha_dM.[^R0077]
- A point mass node adds a discrete mass concentrated at a point, with optional mass-proportional damping subnode.[^R0077]

# Related concepts

- [rayleigh damping](/rate_temperature/rayleigh-damping.md)

[^R0077]: Structural Mechanics Module User's Guide (2017), p. 653, 816, 817
