---
type: Process
title: metal spinning
description: Incremental rotary forming process in which rollers progressively shape a rotating sheet or tube blank over a mandrel to make hollow axisymmetric parts.
tags:
- metal spinning
- incremental forming
- rotary forming
- axisymmetric parts
- shear spinning
- flow forming
sources:
- id: R0076
  resource: /references/R0076.md
  title: Analytical solution of the tooling/workpiece contact interface shape during a flow forming operation
- id: R0387
  resource: /references/R0387.md
  title: Investigation of wrinkling failure mechanics in metal spinning by Box-Behnken design of experiments using finite element method
- id: R0411
  resource: /references/R0411.md
  title: A review of the mechanics of metal spinning
- id: R0496
  resource: /references/R0496.md
  title: A review of process advancement of novel metal spinning
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Metal spinning is an incremental forming process in which one or more rollers are fed against a blank rotating with the spindle, producing continuous, localized plastic deformation that forms hollow, axially symmetric sheet metal components [^R0411][^R0496][^R0387]. The blank is clamped against a mandrel on a spinning lathe and formed onto it in one or several steps [^R0411]. It belongs to the rotary forming family, which also includes flow forming, shear forming, thread rolling and crankshaft fillet rolling [^R0076].

# Key facts

### Process family and scope
- The metal spinning group comprises conventional spinning, shear spinning and tube spinning; the cited review excludes tube spinning because its metal flow resembles extrusion [^R0411].
- Flow forming is a variant of metal spinning whose mechanics differ from shear spinning, with little roller penetration and deformation following the sine rule [^R0076].
- The analytical contact procedure can be extended to metal spinning, shear forming, thread rolling and crankshaft fillet rolling [^R0076].

### Capabilities
- Spinning can form components from about 3 mm to 10 m in diameter and from 0.4 to 25 mm in thickness [^R0411][^R0496].
- Product geometry is largely predetermined by the mandrel shape, so research has focused on predicting wall thickness [^R0411].

### Advantages
- Compared with press forming, spinning needs low forming forces because deformation is localised under the roller, uses simple non-dedicated tooling, and gives high surface finish and improved mechanical strength [^R0411].
- Further reported advantages are good dimensional accuracy, high material utilization, low production cost, improved mechanical properties and the ability to produce lightweight parts [^R0496][^R0387].

### Modelling and gaps
- Spinning is an incremental process with a small deformation zone and changing contact conditions, so numerical models need fine meshes and many time increments, giving long solution times [^R0411].
- Analytical spinning models are well developed but, due to complex deformation, are not accurate and predict trends only [^R0411].
- Numerical methods can give stress, springback and potentially failure and microstructure, but long solution times have prevented true 3D meshes, so thickness-direction stress and strain variation is not reported [^R0411].
- A review identifies gaps in predicting product properties (microstructure, residual stress, springback), in failure mechanisms and failure prediction, and in toolpath design [^R0411].

# Equations
No equations are given in the source notes.

# Practical guidance
- Consider spinning where low forming loads, simple tooling and axisymmetric hollow geometries are required, since the process uses localized deformation under the roller [^R0411][^R0496].

# Related concepts

- [shear spinning](/plasticity/shear-spinning.md)
- [conventional spinning](/tooling_equipment/conventional-spinning.md)
- [flow forming](/plasticity/flow-forming.md)
- [wrinkling failure](/formability_failure/wrinkling-failure.md)
- [roller feed per pass](/process_design_simulation/roller-feed-per-pass.md)
- [feed rate](/process_design_simulation/feed-rate.md)
- [toolpath design](/process_design_simulation/toolpath-design.md)
- [springback](/springback_residual/springback.md)
- [finite element analysis](/process_design_simulation/finite-element-analysis.md)
- [mandrel](/tooling_equipment/mandrel.md)
- [wall thickness distribution](/quality_defects/wall-thickness-distribution.md)
- [tool forces](/tooling_equipment/tool-forces.md)

[^R0076]: Analytical solution of the tooling/workpiece contact interface shape during a flow forming operation (2010), p. 1
[^R0387]: Investigation of wrinkling failure mechanics in metal spinning by Box-Behnken design of experiments using finite element method (2015), p. 2
[^R0411]: A review of the mechanics of metal spinning (2010), p. 1, 2, 3, 13, 14, 20
[^R0496]: A review of process advancement of novel metal spinning (2014), p. 4
