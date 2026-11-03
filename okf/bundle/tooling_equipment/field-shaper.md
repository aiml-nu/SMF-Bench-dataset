---
type: Equipment
title: field shaper
description: A conductive secondary element between the tool coil and workpiece that concentrates the electromagnetic field and pressure onto a target area, trading transfer efficiency against mechanical strength and lifetime.
tags:
- electromagnetic forming
- field shaper
- coil design
- magnetic pressure
- skin depth
- tool coil
aliases:
- fieldshaper
sources:
- id: R0428
  resource: /references/R0428.md
  title: High-Velocity Metal Forming
- id: R0432
  resource: /references/R0432.md
  title: 'Electromagnetic forming: A review'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
A field shaper is a conductive secondary element, typically a slotted or contoured inductor coupled to a multiturn primary coil, that concentrates the magnetic field and magnetic pressure onto a desired area of the workpiece. It also lets the effective coil inductance be increased and tailored. Its design involves a compromise between efficient energy transfer and mechanical strength and lifetime.

# Key facts

### Concentration and coil loading
- Axial slots concentrate the magnetic field into a small area, giving higher current density and field strength than at the outer surface [^R0432]
- Using a field shaper reduces mechanical loading of the tool coil compared with a direct-acting coil, increasing coil lifetime, because forces between shaper and workpiece exceed those between coil and shaper [^R0432][^R0428]
- A field shaper lets high electromagnetic pressure be developed while increasing and tailoring coil inductance; a primary multiturn coil induces current in the shaper which transfers to its bore [^R0428]
- Field-shaper coils are less efficient than a well-designed single-stage coil, but they concentrate large magnetic pressures where needed [^R0428]

### Efficiency and losses
- Process efficiency is reduced by a field shaper due to resistive and inductive losses; losses are lower when the shaper material has high electrical conductivity [^R0432]
- Field shaper material should have high electrical conductivity for efficient energy transfer; copper, copper alloys, aluminum, brass and bronze are commonly used [^R0432]

### Geometry and homogeneity
- The magnetic field and force have a local minimum at the axial gaps, more pronounced for wider gaps, causing circumferential inhomogeneity [^R0432]
- A field shaper shorter than the tool coil loads the coil inhomogeneously and reduces coil lifetime; a longer one lowers energy transfer efficiency [^R0432]
- The concentration area should not be shorter than three times the skin depth, otherwise the magnetic field penetrates it and the pressure cannot build up [^R0432]
- Contouring the field shaper gap by tenths of a millimeter considerably changes the force distribution and can influence the forming trajectory [^R0432]

### Mechanical loading
- Asymmetric field shapers, with the concentration area off the centre plane, see high mechanical loads and should be made of high strength material with generous dimensioning [^R0432]
- A field shaper must transfer magnetic pressure efficiently while bearing high mechanical loads over a long lifetime, so a compromise between these criteria is needed [^R0432]
- A wafer-type field shaper coil can generate electromagnetic pressures up to about 350 MPa (50 ksi) repeatedly without failure [^R0428]

### Production construction
- Production field-shaper coils isolate the core electrically from the primary winding, coupling only electromagnetically, and are liquid cooled for safety [^R0428]

# Equations
- Skin depth condition: the concentration area length $L_{c} \geq 3\delta$, where $L_{c}$ is the concentration area length and $\delta$ is the skin depth [^R0432]
- Magnetic pressure of about $350\ \text{MPa}$ ($50\ \text{ksi}$) is reported for a wafer-type shaper, where $P$ is the electromagnetic pressure [^R0428]

# Practical guidance
- Make the field shaper at least three skin depths long over the concentration area [^R0432]
- Match field shaper length to the tool coil length; a shorter shaper loads the coil unevenly, while a longer one reduces efficiency [^R0432]
- Choose highly conductive shaper materials (copper, copper alloys, aluminum, brass, bronze) to limit losses [^R0432]
- Use high strength, generously dimensioned shapers for asymmetric designs [^R0432]
- Use liquid cooling and electrical isolation of the core from the primary winding in production coils [^R0428]

# Related concepts

- [tool coil](/tooling_equipment/tool-coil.md)
- [magnetic pressure](/plasticity/magnetic-pressure.md)
- [electrical conductivity](/plasticity/electrical-conductivity.md)
- [electromagnetic forming coil](/tooling_equipment/electromagnetic-forming-coil.md)
- [electromagnetic forming](/tooling_equipment/electromagnetic-forming.md)

[^R0428]: High-Velocity Metal Forming (2006), p. 9
[^R0432]: Electromagnetic forming: A review (2011), p. 5, 6, 23
