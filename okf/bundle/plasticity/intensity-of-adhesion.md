---
type: Property
title: intensity of adhesion
description: Scalar internal state variable introduced by Fremond that measures the remaining bonding of an interface, ranging from one (intact) to zero (fully broken).
tags: []
sources:
- id: R0075
  resource: /references/R0075.md
  title: Interface models coupling adhesion and friction
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Scalar internal state variable introduced by Fremond that measures the remaining bonding of an interface, ranging from one (intact) to zero (fully broken).

# Key facts

- The intensity of adhesion is an extra state variable with an associated thermodynamic force, and it sets the evolution of the interface stiffness.[^R0075]
- In the RCCM model the normal and tangential stiffness of the interface scale with the square of the intensity of adhesion.[^R0075]

# Related concepts

- [adhesion](/tribology/adhesion.md)

[^R0075]: Interface models coupling adhesion and friction (2011), p. 3, 7
