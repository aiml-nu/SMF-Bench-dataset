---
type: Equipment
title: servo mechanical press
description: A mechanical press whose ram is driven by servomotors, giving programmable motion and flexibility, with tonnage limited by servomotor capacity and cost unless redundant parallel actuation is used.
tags:
- servo press
- mechanical press
- servomotor
- redundant actuation
- ram motion
- press flexibility
sources:
- id: R0406
  resource: /references/R0406.md
  title: 'Metal Forming: Process, Tools, Design (ed. M. Kazeminezhad)'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
A servo mechanical press is a mechanical press in which servomotors drive the ram, so that the ram motion can be programmed. It combines the mechanical press's speed and energy efficiency with the programmability that traditional mechanical presses lack. Its tonnage is constrained by the capacity and cost of available servomotors, which can be extended by redundant parallel actuation [^R0406].

# Key facts

### Motivation and comparison
- Traditional mechanical presses are fast and energy efficient because of the flywheel but lack flexibility [^R0406].
- Hydraulic presses are programmable but expensive to build and operate because they must stay pressurized [^R0406].
- The main advantage of a servo press is flexibility: the ram motion can be programmed to suit drawing, stamping, blanking and coining [^R0406].

### Servomotor limits
- The cost of a heavy-duty servomotor grows exponentially with nominal power and torque [^R0406].
- Servomotors up to about 200 kW are available from only a few manufacturers [^R0406].
- The tonnage of a servo mechanical press is limited by the capacity of the available servomotors [^R0406].

### Redundant actuation
- Redundant actuation combines two or more servomotors through a 2-DOF or multi-DOF parallel mechanism to form a composite actuator for higher tonnage at lower cost [^R0406].
- Redundant parallel actuation allows a larger machine to be built from existing servomotors [^R0406].
- The redundant scheme tolerates unsynchronized motion between the two servomotors [^R0406].

### Prototypes
- A 200 t prototype using two servomotors in a host/slave control mode was built in the laboratory [^R0406].
- A 200 ton servo press prototype with two-servomotor redundant actuation, based on a double-knuckle design, was built [^R0406].

# Equations
No equations are given in the source notes.

# Practical guidance
- For higher tonnage at lower cost, combine two or more servomotors through a parallel mechanism rather than relying on a single heavy-duty servomotor [^R0406].
- Use a host/slave control mode when driving two servomotors, as in the 200 t prototype [^R0406].

# Related concepts

- [mechanical advantage](/tooling_equipment/mechanical-advantage.md)
- [ram motion](/process_design_simulation/ram-motion.md)
- [pseudo-NURBS](/process_design_simulation/pseudo-nurbs.md)

[^R0406]: Metal Forming: Process, Tools, Design (ed. M. Kazeminezhad) (2012), p. 165, 166, 167, 168, 177, 184, 185
