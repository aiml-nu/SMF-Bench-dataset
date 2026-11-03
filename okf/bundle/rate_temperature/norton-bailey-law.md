---
type: Model
title: norton-bailey law
description: Creep model combining primary and secondary creep via a power of time and effective stress.
tags: []
aliases:
- norton bailey law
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

Creep model combining primary and secondary creep via a power of time and effective stress.

# Key facts

- In the Norton-Bailey law creep strain is proportional to a power of time and a power of effective stress, giving a time-hardening form of Norton law.[^R0077]
- Time and shift parameters are used to initialize a study with prior hardening and to avoid a singular infinite creep rate at zero time.[^R0077]
- The Norton-Bailey coefficient has implicit units depending on n, m and the stress and time units; conversion needs both a reference stress and a reference time.[^R0077]

# Equations

- $\dot{\varepsilon}^{cr}=F_{cr}\,m\left(\frac{t+t_{shift}}{t_{ref}}\right)^{m-1}n_D$ — Time-hardening Norton-Bailey rate; m time-hardening exponent, t time, tshift and tref shift and reference times[^R0077]
- $\varepsilon_{cr}=A_{NB}\sigma_e^{\,n}t^{m}$ — Norton-Bailey creep strain; A_NB coefficient, n stress exponent, m time exponent, t time.[^R0077]

# Related concepts

- [norton creep law](/rate_temperature/norton-law.md)
- [creep](/rate_temperature/creep.md)

[^R0077]: Structural Mechanics Module User's Guide (2017), p. 328, 329, 336
