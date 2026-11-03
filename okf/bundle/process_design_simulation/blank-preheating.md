---
type: Operation
title: blank preheating
description: Furnace heating of the blank before hot forming; energy has direct, set-up and standby components, which are allocated per part by batch size.
tags: []
sources:
- id: R0547
  resource: /references/R0547.md
  title: 'Environmental impact assessment and comparative analysis of hot stamping and cold stamping processes: a cradle-to-gate lifecycle assessment study'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Furnace heating of the blank before hot forming; energy has direct, set-up and standby components, which are allocated per part by batch size.

# Key facts

- Blank preheating energy per part in the study was about 1.38 kWh, of which direct heating was 0.08 kWh per part from set-up and 0.3 kWh from standby allocation, with direct energy at 1 kWh per 1-kWh batch.[^R0547]
- Furnace set-up energy is shared among all parts in a batch before cooldown, and standby energy over the weekly standby hours is divided by the 530 parts heated per week.[^R0547]

# Equations

- $E_{part}=E_{direct}+\frac{E_{setup}}{N_{batch}}+\frac{E_{standby}}{N_{week}}$ — Energy allocated per part: direct heating energy plus furnace set-up energy shared over the batch plus weekly standby energy shared over weekly production (N_batch and N_week are parts per batch and per week).[^R0547]

# Related concepts

- [hot stamping](/hardening_microstructure/hot-stamping.md)
- [artificial ageing](/hardening_microstructure/artificial-ageing.md)

[^R0547]: Environmental impact assessment and comparative analysis of hot stamping and cold stamping processes: a cradle-to-gate lifecycle assessment study (2024), p. 6, 7
