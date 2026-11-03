---
type: Equipment
title: attachment
description: Edge set on a flexible shell that connects to other components via a multibody joint, behaving as a common rigid body.
tags: []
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

Edge set on a flexible shell that connects to other components via a multibody joint, behaving as a common rigid body.

# Key facts

- All selected edges of an attachment behave as if connected by a common rigid body, allowing joints in multibody dynamics to connect parts modeled in different physics interfaces.[^R0077]
- Attachments can be added to boundaries in multibody or solid mechanics, edges in shell, or points in beam interfaces.[^R0077]
- A thermal expansion subnode on an attachment reduces stresses caused by the attachment being rigid while the flexible shell deforms thermally.[^R0077]

# Related concepts

- [thermal expansion of rigid connector](/plasticity/thermal-expansion-of-rigid-connector.md)
- [rigid connector](/process_design_simulation/rigid-connector.md)

[^R0077]: Structural Mechanics Module User's Guide (2017), p. 666
