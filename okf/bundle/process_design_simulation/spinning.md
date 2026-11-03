---
type: Process
title: spinning
description: Spinning is a cold forming process in which a rotating sheet blank is progressively shaped over a mandrel or die by local roller or tool pressure to make rotationally symmetric thin-walled parts.
tags:
- spinning
- rotational forming
- mandrel
- roller forming
- cold forming
- sheet metal
sources:
- id: R0152
  resource: /references/R0152.md
  title: 'ME-215 Engineering Materials and Processes, Chapter 17: Sheet-Forming Processes'
- id: R0179
  resource: /references/R0179.md
  title: 'Description for 3542: Machine Tools, Metal Forming Types'
- id: R0317
  resource: /references/R0317.md
  title: 'Applied Metal Forming: Including FEM Analysis'
- id: R0358
  resource: /references/R0358.md
  title: Recent Developments and Trends in Sheet Metal Forming
- id: R0415
  resource: /references/R0415.md
  title: Forming of Nickel and Cobalt Sheet Alloys
- id: R0487
  resource: /references/R0487.md
  title: A review of spinning, shear forming and flow forming processes
- id: R0494
  resource: /references/R0494.md
  title: 'The technology of Incremental Sheet Forming: A brief review of the history'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Spinning is a cold forming operation in which a rotating flat sheet blank is pressed locally by a roller or tool so that it conforms to a male form or mandrel, producing rotationally symmetric thin-walled parts [^R0152][^R0487][^R0358]. It is performed on spinning lathes and metal spinning machines [^R0179]. Because the tool deforms the workpiece locally, forming forces are much lower than in conventional press forming [^R0487].

# Key facts

### Process and tooling
- The blank is clamped against the mandrel by a tailstock, both rotate, and a roller progressively forms the blank to the mandrel profile [^R0487].
- Two diametrically opposed rollers are used for high gauge or high strength metal to balance the side load a single roller would exert [^R0487].
- Spinning produces shapes such as spheres, hemispheres, cylinders, bells and parabolas [^R0152].
- Spinning is normally used for symmetric products in low to medium large series, such as household cooking equipment [^R0494][^R0317].

### Thickness and conventional spinning
- In conventional spinning the blank diameter is reduced without changing wall thickness, so the final area is roughly equal to the blank area [^R0487][^R0494].
- In conventional spinning, sheet thickness changes only within a very small range [^R0358].
- In shear spinning the blank edge does not move inwards and thickness reduces considerably, with final thickness set by the roller-mandrel gap [^R0494].

### Limits and defects
- The limiting spinning ratio is the largest blank diameter that can be spun into a cup in a single pass divided by the mandrel diameter [^R0358].
- Wrinkling in the free flange is the main formability limit in axisymmetric spinning; it increases with larger mandrel diameter, thicker blanks, higher roller angles and higher roller feeds [^R0358].
- Springback makes the spun cup inner profile larger than the mandrel; it is more pronounced with smaller roller nose radii, higher conical roller angles and higher roller feeds [^R0358].
- Heat-assisted spinning (laser, hot air, friction-induced heating) extends forming limits restricted by work hardening and reduces forming forces [^R0358].

### Nickel alloys
- Power spinning is preferred over manual spinning for nickel alloys; thin alloys 200 and 400 can be manually spun easily [^R0415].
- Nickel alloys are spun at one-half to three-fourths the speed used for softer metals, typically 250 to 1000 rpm lathe speed [^R0415].
- Typical height increase is 25 to 38 mm per operation for alloy 400 with a bar tool, about twice that with a roller or compound-lever tool [^R0415].
- Insufficient intermediate mandrels causes excessive cold work, producing buckles or a pebbled surface that annealing cannot correct [^R0415].

# Practical guidance
- Use two diametrically opposed rollers for high gauge or high strength metal [^R0487].
- For nickel alloys, prefer power spinning, use slower speeds, use multiple mandrels and avoid excessive cold work between intermediate anneals [^R0415].
- Use chromium-plated hardened tool steel for roller and beading tools to reduce metal pickup [^R0415].
- Consider heat-assisted spinning when work hardening restricts forming limits [^R0358].

# Related concepts

- [shear forming](/plasticity/shear-forming.md)
- [wrinkling](/quality_defects/wrinkling.md)
- [springback](/springback_residual/springback.md)
- [shear spinning](/plasticity/shear-spinning.md)
- [flow forming](/plasticity/flow-forming.md)
- [metal forming machine tool](/tooling_equipment/metal-forming-machine-tool.md)
- [deep drawing](/process_design_simulation/deep-drawing.md)
- [work hardening](/hardening_microstructure/work-hardening.md)
- [critical cold work](/hardening_microstructure/critical-cold-work.md)
- [lubricant](/tribology/lubricant.md)
- [buckling](/formability_failure/buckling.md)
- [feed ratio](/process_design_simulation/feed-ratio.md)

[^R0152]: ME-215 Engineering Materials and Processes, Chapter 17: Sheet-Forming Processes (), p. 32
[^R0179]: Description for 3542: Machine Tools, Metal Forming Types (), p. 2
[^R0317]: Applied Metal Forming: Including FEM Analysis (2010), p. 41
[^R0358]: Recent Developments and Trends in Sheet Metal Forming (2020), p. 28, 29, 30, 32, 33
[^R0415]: Forming of Nickel and Cobalt Sheet Alloys (2006), p. 8
[^R0487]: A review of spinning, shear forming and flow forming processes (2003), p. 1, 5
[^R0494]: The technology of Incremental Sheet Forming: A brief review of the history (2010), p. 1, 3
