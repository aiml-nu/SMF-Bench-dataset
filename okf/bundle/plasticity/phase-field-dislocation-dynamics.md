---
type: Model
title: phase field dislocation dynamics
description: Mesoscale model that represents dislocations as phase fields measuring slip in units of Burgers vector on each slip system, evolved by energy minimisation including elastic interaction, obstacles and applied resolved shear stress.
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

Mesoscale model that represents dislocations as phase fields measuring slip in units of Burgers vector on each slip system, evolved by energy minimisation including elastic interaction, obstacles and applied resolved shear stress.

# Key facts

- Dislocations are represented by phase fields that describe the amount of slip in units of the Burgers vector on each slip system.[^R0113]
- The total energy includes elastic interaction energy, a term for the externally applied resolved shear stress on the slip plane, and irreversible dislocation-obstacle costs incorporated through time-discretised incremental work minimisation.[^R0113]
- In the simplified 2D single slip system case, closed form analytical solutions for the phase field exist, requiring no numerical grid.[^R0113]
- Phase field microelasticity and phase field dislocation models compute dislocation structures from a slip phase field minimizing an elastic energy whose Fourier-space form is obtained from the Green's function of the elastic medium.[^R0113]

# Equations

- $\sigma_{ij,j}=0$ — Equilibrium condition for stress, with sigma_ij the stress tensor (no body forces).[^R0113]
- $\sigma_{ij}=c_{ijkl}(u_{k,l}-\beta^p_{kl})$ — Stress-strain relation where c_ijkl are elastic constants, u displacement gradient, beta^p plastic distortion.[^R0113]
- $E=\frac{1}{2}\int c_{klrs}\beta^e_{kl}\beta^e_{rs}\,d^3x$ — Elastic energy of an eigenstrain field beta^e with stiffness tensor c, integrated over the volume; in Fourier space it becomes a k-space integral with Green's function terms[^R0113]

# Related concepts

- [peierls stress](/plasticity/peierls-stress.md)
- [resolved shear stress](/plasticity/resolved-shear-stress.md)
- [grain boundary](/hardening_microstructure/grain-boundary.md)
- [reverse plastic strain](/hardening_microstructure/reverse-plastic-strain.md)
- [dislocation obstacle interaction](/plasticity/dislocation-obstacle-interaction.md)

[^R0113]: Phase field modeling of the defect evolution and failure (2016), p. 6, 11, 14, 15, 29, 30, 133, 145, 146
