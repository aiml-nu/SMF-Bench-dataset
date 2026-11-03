---
type: Model
title: adhesion and decohesion in contact
description: Adhesive contact modelling between contacting boundaries, with activation criteria, normal and shear stiffness, and traction separation laws for decohesion.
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

Adhesive contact modelling between contacting boundaries, with activation criteria, normal and shear stiffness, and traction separation laws for decohesion.

# Key facts

- Adhesion requires penalty contact with no offset in the penalty stiffness function; if friction and adhesion are both defined, friction is ignored once the adhesion criterion is fulfilled.[^R0077]
- Adhesion can be activated by a minimum contact pressure, by a gap value (negative gap means overlap is needed), by a user-defined Boolean, or set to always active.[^R0077]
- Decohesion uses a traction separation law with tensile strength, shear strength, and tensile and shear energy release rates; the failure criterion is either power law or Benzeggagh-Kenane with a mode mixity exponent.[^R0077]

# Related concepts

- [contact pressure penalty factor](/tribology/contact-pressure-penalty-factor.md)
- [friction model in contact analysis](/tribology/friction-model-in-contact-analysis.md)
- [traction-separation law](/formability_failure/traction-separation-law.md)

[^R0077]: Structural Mechanics Module User's Guide (2017), p. 574, 575, 576
