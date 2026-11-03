---
type: Property
title: harmonic load phase
description: The phase angle of a harmonic load in frequency response analysis, specified separately from the load amplitude in a Phase subnode.
tags:
- harmonic load
- phase angle
- frequency response
- frequency domain
- excitation
- load phase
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
The harmonic load phase is the phase angle applied to a harmonic load in frequency-domain analysis. It shifts the harmonic load in time relative to its amplitude. In frequency response analysis it is split from the amplitude and prescribed in a Phase subnode. [^R0077]

# Key facts

### Specification
- The harmonic load is defined by an amplitude specified in the load node and a phase angle specified in a phase subnode. [^R0077]
- The phase can vary with excitation frequency, and the amplitude and phase shift can vary with excitation frequency f. [^R0077]
- Phase is entered in radians by default; appending deg to a value specifies it in degrees. [^R0077]

### Interaction with complex loads
- If the parent load is complex-valued, the phase from the phase subnode is added to the phase already contained in the load. [^R0077]

# Equations
- $F_{freq}(f) = F(f)\cos(2\pi f t + \varphi)$, harmonic load, where $F(f)$ is the amplitude at frequency $f$, $t$ is time, and $\varphi$ is the load phase. [^R0077]
- $F(f)\cos(2\pi f t + \varphi)$, harmonic load with amplitude $F(f)$ at frequency $f$, phase angle $\varphi$ and time $t$. [^R0077]

# Practical guidance
- Enter the phase in radians by default, or append deg to the value to enter it in degrees. [^R0077]

# Related concepts

- [harmonic perturbation](/process_design_simulation/harmonic-perturbation.md)
- [rayleigh damping](/rate_temperature/rayleigh-damping.md)

[^R0077]: Structural Mechanics Module User's Guide (2017), p. 580, 668, 817, 818
