---
type: Operation
title: centrifugal acceleration load
description: Body load used for static analysis of rotating parts, acting radially outward from the rotation axis.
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

Body load used for static analysis of rotating parts, acting radially outward from the rotation axis.

# Key facts

- For rotating parts under static conditions, use centrifugal acceleration loads.[^R0077]
- The radial body load is proportional to density, the square of angular frequency, and radial distance from the axis.[^R0077]

# Equations

- $K_r=\rho\omega^2 r$ — Radial body force per volume; rho is material density, omega is angular frequency, r is radial distance from the rotation axis.[^R0077]

# Related concepts

- [body load](/process_design_simulation/body-load.md)

[^R0077]: Structural Mechanics Module User's Guide (2017), p. 76
