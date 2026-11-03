---
type: Property
title: stored energy
description: Energy stored in a deformed metal's lattice defects, mainly dislocations, which drives recovery and recrystallization.
tags:
- stored energy
- dislocations
- recovery
- recrystallization
- driving force
- cold deformation
sources:
- id: R0110
  resource: /references/R0110.md
  title: Static Recovery of a Clad Aluminum Alloy After Cold Rolling
- id: R0111
  resource: /references/R0111.md
  title: Deformation Microstructure and Recovery
- id: R0112
  resource: /references/R0112.md
  title: Introduction (Chapter 1)
- id: R0291
  resource: /references/R0291.md
  title: Crystal plasticity analysis of constitutive behavior of 5754 aluminum sheet deformed along bi-linear strain paths
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Stored energy is the energy held in a metal after plastic deformation, mainly in dislocations and other lattice defects. It is the driving force for recovery and recrystallization. Its value depends on dislocation density, crystallographic orientation and the macroscopic stress applied [^R0110][^R0111][^R0112].

# Key facts

### Origin and magnitude
- Stored energy is held in dislocations created by plastic deformation and supplies the driving force for recovery and recrystallization [^R0110][^R0111][^R0291].
- Annealed metals have a dislocation density of about 10^8 to 10^10 per m^2, rising to about 10^13 to 10^14 per m^2 after 10% deformation [^R0111].
- In cold worked copper, a dislocation density of 10^15 to 10^16 m^-2 (shear modulus 4.2e10 N/m2, Burgers vector 0.26 nm) gives a stored energy of 2e6 to 2e7 J/m3 (10-100 J/mol) [^R0112].
- That stored energy gives a driving pressure for recrystallization of about 2 to 20 MPa [^R0112].

### Dependence on orientation and alloy
- Different crystallographic orientations store different amounts of energy for the same macroscopic stress, which controls how it is released during stress relief [^R0110].
- Solute magnesium in Al-Mg alloys causes high stored energy after deformation, providing a large driving force for static recovery [^R0291].
- In a 72% cold-rolled clad sheet, deformation stored energy was higher in the AA6XXX sub-surface than in the inter-alloy layer [^R0110].
- Stored energy drives faster recovery in the core AA6XXX than in the inter-alloy region [^R0110].
- Core AA6XXX needs a higher temperature to start recrystallization because most of its stored energy is consumed during recovery first [^R0110].

### Release behaviour
- Stored energy is released during recovery; because it is proportional to dislocation density, recovery slows as it decreases [^R0111].

# Equations
- Stored energy per unit volume in subgrain boundaries: $E_d=\alpha\gamma_s/D$, where $E_d$ is stored energy per unit volume, $\alpha$ is a geometric constant (about 3 for an equiaxed 3D structure), $\gamma_s$ is the boundary energy and $D$ is the cell or subgrain size [^R0111].
- Stored energy at very low strain without cell structure: $E_d=\frac{1}{2}\rho G b^2$, where $\rho$ is dislocation density, $G$ is shear modulus and $b$ is the Burgers vector [^R0111].

# Related concepts

- [recrystallization](/hardening_microstructure/recrystallization.md)
- [dislocation density](/hardening_microstructure/dislocation-density.md)
- [recovery](/hardening_microstructure/recovery.md)
- [static recovery](/hardening_microstructure/static-recovery.md)
- [driving pressure](/hardening_microstructure/driving-pressure.md)
- [room temperature recovery](/hardening_microstructure/room-temperature-recovery.md)

[^R0110]: Static Recovery of a Clad Aluminum Alloy After Cold Rolling (2011), p. 94, 95, 99
[^R0111]: Deformation Microstructure and Recovery (2020), p. 4, 12
[^R0112]: Introduction (Chapter 1) (2004), p. 10
[^R0291]: Crystal plasticity analysis of constitutive behavior of 5754 aluminum sheet deformed along bi-linear strain paths (2012), p. 8
