---
type: Property
title: temperature dependent material data
description: Material properties such as Young's modulus, thermal expansion coefficient and yield stress may depend on temperature and must be supplied with a temperature input in the model.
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

Material properties such as Young's modulus, thermal expansion coefficient and yield stress may depend on temperature and must be supplied with a temperature input in the model.

# Key facts

- Young's modulus, coefficient of thermal expansion and yield stress can depend significantly on temperature; library materials often include these dependencies.[^R0077]
- Temperature for temperature-dependent properties must be entered in the Model Inputs section of the relevant physics node, either explicitly or by linking to a temperature variable from another physics interface.[^R0077]

# Related concepts

- [thermal expansion](/rate_temperature/thermal-expansion.md)
- [coefficient of thermal expansion](/rate_temperature/coefficient-of-thermal-expansion.md)
- [yield stress](/plasticity/yield-stress.md)

[^R0077]: Structural Mechanics Module User's Guide (2017), p. 165, 166
