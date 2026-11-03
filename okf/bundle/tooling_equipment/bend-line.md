---
type: Property
title: bend line
description: The location on a sheet where the bending force is applied and along which the sheet bends.
tags:
- bending
- sheet metal
- bend line
- roll forming
- design
sources:
- id: R0225
  resource: /references/R0225.md
  title: 'Sheet Metal Bending: Definition, Purpose, How It Works, Advantages, and Examples'
- id: R0490
  resource: /references/R0490.md
  title: Roll Forming Handbook
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
A bend line is the location on the sheet where the bending force is exerted, and the sheet bends along this line. Its position must be calculated during design. In roll forming, bend lines are also the places where bending occurs, and the sequence in which bends are formed determines pass design.

# Key facts
- The bend line is the point where the force is exerted and bending occurs along it, so its location must be calculated during design. [^R0225]
- The accuracy of the bend location depends on the accuracy of the cut edges used as reference data. [^R0225]
- Curved elements can be bent with constant arc length, constant radius, or a mixture of both. [^R0490]
- Several bend lines formed at the same time are generally favoured by constant arc. [^R0490]

# Practical guidance
- Use accurately cut edges as reference data when locating the bend, since bend location accuracy depends on them. [^R0225]
- Where several bend lines are formed at the same time, constant arc is generally favoured. [^R0490]

# Related concepts

- [press brake](/tooling_equipment/press-brake.md)
- [laser cutting](/tooling_equipment/laser-cutting.md)
- [constant arc length forming](/process_design_simulation/constant-arc-length-forming.md)
- [constant radius forming](/process_design_simulation/constant-radius-forming.md)

[^R0225]: Sheet Metal Bending: Definition, Purpose, How It Works, Advantages, and Examples (2023), p. 5, 6
[^R0490]: Roll Forming Handbook (2005), p. 105, 108
