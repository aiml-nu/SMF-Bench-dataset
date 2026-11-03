---
type: Property
title: magnetic pressure
description: Magnetic pressure is the Maxwell pressure that the tool coil's magnetic field exerts on the workpiece in electromagnetic forming, driving its acceleration and deformation.
tags:
- magnetic-pressure
- electromagnetic-forming
- maxwell-pressure
- coil-design
- skin-depth
- pressure-pulse
sources:
- id: R0432
  resource: /references/R0432.md
  title: 'Electromagnetic forming: A review'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Magnetic pressure is the pressure exerted on the workpiece by the magnetic field of the tool coil in electromagnetic forming. It acts nearly orthogonal to the workpiece surface, is derived from the magnetic field strength in the gap and the penetrated field, and drives the workpiece's acceleration and deformation. [^R0432]

# Key facts
### Action and onset
- The magnetic pressure acts nearly orthogonal to the workpiece surface and only in areas close to the coil windings, so deformation starts in these areas. [^R0432]
- Workpiece velocities on the order of 1e2 m/s are achievable from the magnetic pressure. [^R0432]
- The magnetic pressure pulse is transferred into kinetic energy of the workpiece and into forming energy. [^R0432]

### Field dependence and coil geometry
- Magnetic pressure is proportional to the square of the magnetic field strength. [^R0432]
- Field strength is stated to be proportional to the pitch of the coil. [^R0432] The equation given for the same relation is written as H proportional to 1/p, which disagrees with the proportional statement in the text; both are kept here as stated in the notes. [^R0432]
- Locally increasing the width of coil turns reduces the local pressure, and locally decreasing it raises the pressure; this is used to focus pressure for forming V-shaped die geometries. [^R0432]

### Modelling and skin-depth effects
- When the skin depth is small compared with wall thickness, the penetrated field is neglected; a stated criterion is wall thickness at least 1.5 times skin depth. [^R0432]
- Neglecting workpiece deformation can overestimate the magnetic pressure. [^R0432]
- As the gap widens, the pressure maximum moves from the coil centre toward the outer coil regions. [^R0432]
- The maximum amplitude of magnetic pressure is nearly proportional to the square root of the workpiece electrical conductivity, according to von Finckenstein (1967). [^R0432]

### Energy and limits
- Increasing charging energy increases the magnetic pressure and generally improves forming results when a mandrel is not limiting deformation. [^R0432]
- An upper limit on magnetic pressure is set by the force needed to remove the mandrel after compression. [^R0432]

# Equations
- $p(t)=\tfrac{1}{2}H_{gap}^{2}(t)$, where $p$ is the magnetic pressure and $H_{gap}$ is the magnetic field strength in the gap; the penetrated field is neglected. [^R0432]
- $p(r,t)=\tfrac{1}{2}\left(H_{gap}^{2}(t)-H_{pen}^{2}(t)\right)$, where $r$ is position, $H_{gap}$ is the gap field strength and $H_{pen}$ is the penetrated field. [^R0432]
- $p_m \propto H^2$, where $p_m$ is the magnetic pressure and $H$ is the field strength; the notes also give $H \propto 1/p$ for the coil pitch relation, with $p$ the pitch, which conflicts with the text stating proportionality. [^R0432]

# Practical guidance
- Increase charging energy to raise magnetic pressure when a mandrel is not limiting deformation. [^R0432]
- Tailor local pressure by widening coil turns locally to reduce pressure, or narrowing them locally to raise it, for example to focus pressure for V-shaped die geometries. [^R0432]
- Keep the magnetic pressure below the level where the force needed to remove the mandrel after compression becomes limiting. [^R0432]

# Related concepts

- [tool coil](/tooling_equipment/tool-coil.md)
- [lorentz force](/plasticity/lorentz-force.md)
- [skin effect](/plasticity/skin-effect.md)
- [gap width](/process_design_simulation/gap-width.md)
- [charging energy](/tooling_equipment/charging-energy.md)
- [electromagnetic forming](/tooling_equipment/electromagnetic-forming.md)
- [electrical conductivity of workpiece](/process_design_simulation/electrical-conductivity-of-workpiece.md)
- [energy transfer efficiency](/economics_sustainability/energy-transfer-efficiency.md)

[^R0432]: Electromagnetic forming: A review (2011), p. 4, 7, 13, 14, 15, 16, 21, 24, 25
