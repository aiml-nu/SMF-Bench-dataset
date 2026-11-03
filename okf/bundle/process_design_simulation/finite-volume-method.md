---
type: Operation
title: finite volume method
description: Discretization used to solve the structural displacement field in the MEMOSA phase field implementation, with source terms depending on the constitutive model.
tags: []
sources:
- id: R0113
  resource: /references/R0113.md
  title: Phase field modeling of the defect evolution and failure
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Discretization used to solve the structural displacement field in the MEMOSA phase field implementation, with source terms depending on the constitutive model.

# Key facts

- The structure source discretization implements the finite volume method for the displacement field, and different material constitutive models lead to different source term expressions.[^R0113]

# Related concepts

- [phase field damage model](/formability_failure/phase-field-damage-model.md)

[^R0113]: Phase field modeling of the defect evolution and failure (2016), p. 154
