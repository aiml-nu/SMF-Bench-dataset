---
type: Property
title: mechanical advantage
description: Ratio of output force to input torque in a press linkage; a high value lowers the torque needed from the servomotors.
tags: []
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

Ratio of output force to input torque in a press linkage; a high value lowers the torque needed from the servomotors.

# Key facts

- For the symmetric two-servomotor parallel mechanism, the overall mechanical advantage stays constant and depends only on the screw lead, even though individual servomotor torques vary with time.[^R0406]
- Because the mechanical advantage is constant, the composite actuator tolerates unsynchronised servomotors without losing mechanical advantage.[^R0406]
- For a servo mechanical press, a high mechanical advantage in the punching mechanism lowers the torque required from the servomotors.[^R0406]
- The reciprocal of the mechanical advantage of the punching mechanism is used as a performance index, defined as input force over output force of the mechanism.[^R0406]

# Equations

- $\eta_{ma}=\frac{F_{out}}{M_{in1}+M_{in2}}$ — Mechanical advantage of the composite actuator: F_out output force, M_in1 and M_in2 input torques of the two servomotors (simplified form in the source uses screw leads and link angles).[^R0406]
- $\eta_{ma}=\frac{F_{in}}{F_{out}}=\frac{\sin\theta_2\sin(\theta_3-\theta_1)}{\sin\theta_3\sin(\theta_2-\theta_1)}$ — Reciprocal mechanical advantage of the punching linkage; F_in and F_out are input and output forces, theta1, theta2, theta3 are link angles of AB, CB and BD measured from the horizontal axis.[^R0406]

# Related concepts

- [servo mechanical press](/tooling_equipment/servo-mechanical-press.md)
- [performance atlas](/process_design_simulation/performance-atlas.md)

[^R0406]: Metal Forming: Process, Tools, Design (ed. M. Kazeminezhad) (2012), p. 169, 172, 173
