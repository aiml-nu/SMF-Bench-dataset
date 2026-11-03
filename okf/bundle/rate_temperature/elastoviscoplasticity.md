---
type: Model
title: elastoviscoplasticity
description: Perzyna-type model combining a yield function with a strain-rate-dependent flow stress.
tags: []
sources:
- id: R0555
  resource: /references/R0555.md
  title: 'Chapter 1: mathematical background - in Metal Forming Analysis (R.H. Wagoner, J.-L. Chenot)'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Perzyna-type model combining a yield function with a strain-rate-dependent flow stress.

# Key facts

- Perzyna's model adds a true yield function to viscoplasticity so that no strain occurs below the zero-rate yield stress.[^R0555]

# Equations

- $\dot\varepsilon^p=\frac{\partial\phi'}{\partial\sigma}$ — viscoplastic strain rate from complementary potential phi'[^R0555]

# Related concepts

- [norton-hoff law](/hardening_microstructure/norton-hoff-law.md)

[^R0555]: Chapter 1: mathematical background - in Metal Forming Analysis (R.H. Wagoner, J.-L. Chenot) (2001), p. 14
