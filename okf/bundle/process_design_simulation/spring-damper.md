---
type: Equipment
title: spring-damper
description: A two-point truss element combining an elastic spring and a viscous damper acting along the line between two connection points.
tags:
- spring
- damper
- truss
- elastic
- viscous
- material model
aliases:
- spring damper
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
The spring damper is a truss material model representing an elastic spring, a viscous damper, or both acting between two points. It is a two-point element that acts along the line joining its connection points. The spring force depends on the extension relative to a free length, and the damping force depends on the rate of change of extension.

# Key facts

### Spring definition
- Spring type can be a constant spring stiffness k or a force as a function of spring extension [^R0077]
- The default spring force expression corresponds to a linear spring with stiffness 1 N/m [^R0077]
- The spring force is the spring constant times the spring extension, and the extension is the current spring length minus the free length [^R0077]

### Spring action and deactivation
- Spring action can be bidirectional, tension only, or compression only [^R0077]
- A deactivation condition such as an extension threshold can break a spring; permanent deactivation removes it, otherwise it reactivates when the points come close enough [^R0077]
- A spring can be deactivated under conditions such as active only in tension or breaking at a set elongation, implemented via an activation indicator [^R0077]

### Damping
- The viscous damping force is the damping coefficient times the rate of change of extension; in the frequency domain a loss factor eta can be used instead [^R0077]

# Equations
- Initial extension: $\Delta l_0 = l_f - l_0$, where $l_f$ is the free length and $l_0$ is the initial distance between connection points [^R0077]
- Spring force: $F_s = k\,\Delta l$, where $F_s$ is the spring force, $k$ the spring constant and $\Delta l$ the extension [^R0077]
- Damping force in frequency domain: $F_d = i\omega c\,\Delta l + i\eta F_s$, where $\omega$ is the angular frequency, $c$ the damping coefficient and $\eta$ the loss factor [^R0077]

# Related concepts

- [free length](/process_design_simulation/free-length.md)
- [truss element](/process_design_simulation/truss-element.md)

[^R0077]: Structural Mechanics Module User's Guide (2017), p. 797, 798, 810, 811
