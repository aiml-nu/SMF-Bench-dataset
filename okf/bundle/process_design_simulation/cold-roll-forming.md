---
type: Process
title: cold roll forming
description: Cold roll forming is a continuous incremental sheet forming process that shapes strip through successive roll stations into a uniform longitudinal profile.
tags:
- roll forming
- incremental forming
- sheet metal
- continuous process
- UHSS
- springback
sources:
- id: R0408
  resource: /references/R0408.md
  title: The prediction of deformation length in cold roll-forming
- id: R0513
  resource: /references/R0513.md
  title: The effect of process and geometric parameters on longitudinal edge strain and product defects in cold roll forming
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Cold roll forming is a continuous process that forms sheet, strip or coil into uniform cross-section shapes by feeding the strip through successive tandem roll pairs. Each pair adds an incremental deformation until the prescribed cross-section is produced [^R0408][^R0513]. It is a continuous incremental sheet forming process that builds a longitudinal profile through sequential rotating roll stations [^R0513].

# Key facts

### Capability and applications
- Allows high-strength, low-ductility materials to be formed to tight radii, with less springback than bending operations [^R0513].
- Traditionally used for gutters, roofing, windows and doors where dimensional accuracy requirements are not stringent [^R0513].
- Increasingly used for automotive structural and crash components made from UHSS [^R0513].

### Process and design
- Deformation is complex, so roll design often relies on trial and error [^R0408].
- In a laboratory roll former, a channel section was formed in one station with the strip fed from a feeder [^R0513].
- In that laboratory roll former, the bottom shaft of each station is driven separately by an AC motor, giving a line speed of 17.3 mm/s [^R0513].
- Laboratory trials were run without lubrication [^R0513].

# Practical guidance
- Roll design often relies on trial and error because the deformation is complex [^R0408].

# Related concepts

- [deformation length](/process_design_simulation/deformation-length.md)
- [forming angle method](/process_design_simulation/forming-angle-method.md)
- [roll station](/tooling_equipment/roll-station.md)
- [longitudinal edge strain](/formability_failure/longitudinal-edge-strain.md)
- [springback](/springback_residual/springback.md)
- [longitudinal bow](/quality_defects/longitudinal-bow.md)
- [inter-station distance](/process_design_simulation/inter-station-distance.md)
- [forming angle](/process_design_simulation/forming-angle.md)

[^R0408]: The prediction of deformation length in cold roll-forming (1984), p. 1, 2
[^R0513]: The effect of process and geometric parameters on longitudinal edge strain and product defects in cold roll forming (2017), p. 1, 3, 4
