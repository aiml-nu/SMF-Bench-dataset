---
type: Property
title: lathe cutter bit clearance and rake angles
description: Tool geometry angles that control chip removal, edge strength and tool life; recommended values depend on workpiece material.
tags: []
sources:
- id: R0328
  resource: /references/R0328.md
  title: 'TO 34-1-10 Technical Manual: Machining Equipment and Fundamentals'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Tool geometry angles that control chip removal, edge strength and tool life; recommended values depend on workpiece material.

# Key facts

- Incorrect clearance or rake angles can cause weakened or broken cutting edges, overheating and reduced tool life.[^R0328]
- To optimise angles, add the cutter tool holder angle to the end clearance angle and subtract it from the back rake angle.[^R0328]
- Recommended back rake for aluminium is 10 to 30 degrees and for mild steel 8 to 17 degrees; side clearance for most steels is 5 to 12 degrees.[^R0328]
- Lip angle varies with material, e.g. about 61 degrees for soft steel and 85 degrees for hard cast iron.[^R0328]

# Equations

- $\alpha_{\text{end,set}} = \alpha_{\text{end}} + \delta_{\text{holder}},\quad \gamma_{\text{back,set}} = \gamma_{\text{back}} - \delta_{\text{holder}}$ — Setting rule: the end clearance angle is increased and back rake reduced by the cutter tool holder angle delta (holder angle).[^R0328]

# Related concepts

- [lathe cutter bit](/tooling_equipment/lathe-cutter-bit.md)

[^R0328]: TO 34-1-10 Technical Manual: Machining Equipment and Fundamentals (2025), p. 93, 94
