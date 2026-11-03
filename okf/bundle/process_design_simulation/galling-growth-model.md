---
type: Model
title: galling growth model
description: A galling growth model describes the increase of adhesion area on a tool as a function of pressure, surface expansion, temperature and sliding distance.
tags: []
sources:
- id: R0474
  resource: /references/R0474.md
  title: Galling phenomena in metal forming
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

A galling growth model describes the increase of adhesion area on a tool as a function of pressure, surface expansion, temperature and sliding distance.

# Key facts

- The galling increment is governed by contact pressure, surface area expansion, equivalent thermal conductivity, temperature and sliding increment, with the adhesion area degree defined as the adhered area divided by the inspected area.[^R0474]
- The galling growth model agrees with experiments at small slip distances but deviates at long distances because three-dimensional adhesion growth and local heat generation are not modelled.[^R0474]

# Equations

- $\mathrm{d}s = f(P)\,\exp\!\left(-\frac{K}{T}\right)\,\mathrm{d}L$ — Galling increment: ds is the adhesion area degree increment, f(P) a pressure function, K a material-pair coefficient, T interface temperature, dL the slip distance increment (form as reported; other symbols include surface expansion ratio and yield stress Y in the pressure function).[^R0474]

# Related concepts

- [galling](/tribology/galling.md)
- [contact pressure](/tribology/contact-pressure.md)
- [interface temperature](/rate_temperature/interface-temperature.md)
- [wear model](/process_design_simulation/wear-model.md)

[^R0474]: Galling phenomena in metal forming (2021), p. 14
