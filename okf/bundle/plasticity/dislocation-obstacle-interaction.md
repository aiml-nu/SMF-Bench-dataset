---
type: Phenomenon
title: dislocation obstacle interaction
description: Irreversible interaction of dislocations with intragranular obstacles and grain boundaries, modelled with an incremental work function in a phase field framework.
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

Irreversible interaction of dislocations with intragranular obstacles and grain boundaries, modelled with an incremental work function in a phase field framework.

# Key facts

- The irreversible dislocation-obstacle interaction is modelled by an incremental work containing the elastic energy difference plus an obstacle strength field times the absolute change in the slip phase field, making the minimization depend on the previous state.[^R0113]

# Equations

- $W[\xi^{n+1}|\xi^n]=E[\xi^{n+1}]-E[\xi^n]+\int f(x)\,|\xi^{n+1}(x)-\xi^n(x)|\,d^2x$ — Incremental work for one slip system: E elastic energy, f obstacle strength field, xi slip phase field; the absolute-value term enforces irreversibility[^R0113]

# Related concepts

- [phase field dislocation dynamics](/plasticity/phase-field-dislocation-dynamics.md)
- [peierls stress](/plasticity/peierls-stress.md)

[^R0113]: Phase field modeling of the defect evolution and failure (2016), p. 147
