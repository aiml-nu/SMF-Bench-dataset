---
type: Operation
title: wiener filtering
description: Least-squares filter that estimates signal from noise using a recorded noise signature, preferred when signal and noise frequencies overlap.
tags: []
sources:
- id: R0011
  resource: /references/R0011.md
  title: Intermittent Plasticity in the Presence of Complex Microstructures
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Least-squares filter that estimates signal from noise using a recorded noise signature, preferred when signal and noise frequencies overlap.

# Key facts

- Wiener filtering needs only a noise file recorded with zero displacement rate as user input and is the preferred method; FIR filtering is used when signal content lies close to the Nyquist frequency.[^R0011]
- The Wiener coefficient equals 1 where noise is negligible and 0 where only noise is present.[^R0011]

# Equations

- $\Phi(f)=\frac{|S(f)|^2}{|S(f)|^2+|N(f)|^2}$ — Wiener coefficient at frequency f, with signal amplitude S and noise amplitude N.[^R0011]
- $\Phi(f)=\frac{|C(f)|^2-|N(f)|^2}{|C(f)|^2}$ — Wiener coefficient expressed with corrupted signal C = signal plus noise, for uncorrelated signal and noise.[^R0011]

# Related concepts

- [fir filtering](/testing_characterisation/fir-filtering.md)
- [noise threshold](/testing_characterisation/noise-threshold.md)

[^R0011]: Intermittent Plasticity in the Presence of Complex Microstructures (2022), p. 37, 38
