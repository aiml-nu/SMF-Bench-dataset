---
type: Operation
title: slide-line
description: Contact definition in finite element sheet forming models between tools and sheet, used to limit mesh and control contact.
tags: []
sources:
- id: R0360
  resource: /references/R0360.md
  title: Finite Element Analysis of Sheet Metal Forming Process
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Contact definition in finite element sheet forming models between tools and sheet, used to limit mesh and control contact.

# Key facts

- Slide-lines must be continuous and should not subtend an angle greater than 90 degrees; sharp corners are best described by two separate slides.[^R0360]
- Only the expected contact region should be defined as a slide-line and coarse mesh in the contact region should be avoided.[^R0360]
- Penetration of the sheet into tools can be reduced by changing the stiffness scale of the slide-line.[^R0360]

# Related concepts

- [finite element analysis](/process_design_simulation/finite-element-analysis.md)
- [sliding-sticking condition](/tribology/sliding-sticking-condition.md)

[^R0360]: Finite Element Analysis of Sheet Metal Forming Process (2009), p. 6
