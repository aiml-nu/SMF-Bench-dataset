---
type: Operation
title: post-weld heat treatment
description: Heat treatment applied to welds to relax residual stress, relying on reduced yield stress and creep at elevated temperature.
tags: []
sources:
- id: R0311
  resource: /references/R0311.md
  title: Residual stress and its role in failure
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Heat treatment applied to welds to relax residual stress, relying on reduced yield stress and creep at elevated temperature.

# Key facts

- Slow heat-up and cool-down rates of about 1 °C per hour per 25 mm thickness in steel are recommended for uniform post-weld heat treatment.[^R0311]
- Local post-weld heat treatment is less effective than global treatment; for a tube weld the heated band should exceed 2.5√(Rt), with R and t the tube radius and thickness.[^R0311]
- Stress relief occurs by plasticity from reduced yield stress at temperature and by creep over longer times; excessive temperature may cause recrystallisation altering yield stress.[^R0311]

# Equations

- $\frac{\sigma_{rs}(T,t)}{\sigma_{rs}^{o}}=\exp\left[-C\exp\left(-\frac{\Delta H}{kT}\right)t^{m}\right]$ — Fraction of near-surface residual stress retained after annealing at temperature T (K) for time t (min); sigma_rs^o is initial stress, ΔH activation enthalpy, m exponent, C rate constant, k Boltzmann constant.[^R0311]

# Related concepts

- [residual stress](/springback_residual/residual-stress.md)
- [creep](/rate_temperature/creep.md)
- [recrystallization](/hardening_microstructure/recrystallization.md)

[^R0311]: Residual stress and its role in failure (2007), p. 25, 26
