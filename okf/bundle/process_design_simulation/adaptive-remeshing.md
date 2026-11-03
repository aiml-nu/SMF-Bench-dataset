---
type: Operation
title: adaptive remeshing
description: Generating a refined mesh from a coarse trial solution so that the error stays below a prescribed value using as few elements as possible.
tags: []
sources:
- id: R0577
  resource: /references/R0577.md
  title: 'Chapter 12: recent research topics - in Metal Forming Analysis (R.H. Wagoner, J.-L. Chenot)'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Generating a refined mesh from a coarse trial solution so that the error stays below a prescribed value using as few elements as possible.

# Key facts

- The refinement factor for an element is estimated from its error indicator, the convergence order p and the target global error; it equals 1 when the error equals the target and is uniform.[^R0577]
- The uniform error per fine element is found from the target error e0 and the coarse element errors, which allows elements to be subdivided with refinement factor r_E.[^R0577]
- Adaptive remeshing first refines boundary segments longer than the optimal size, then refines internal sides and re-triangulates, and finally smooths nodes with adaptation-aware weights.[^R0577]
- In orthogonal machining simulation with adaptive remeshing, a relative energy norm accuracy of 10% required a maximum-to-minimum mesh size ratio of about 35 near the cutting edge and shear zone.[^R0577]

# Equations

- $r_E \cong \frac{|e_H|_E^{-1/(p+1)}}{\left(\sum_{E'}|e_H|_{E'}^{2/(p+1)}\right)^{1/(2p)}}\, e_0^{1/p}$ — refinement factor of coarse element E; e_H coarse error, e_0 target error, p convergence order[^R0577]
- $|e_h|\sim C h^p$ — error decreases as mesh size h to power p; p=2 for elastic 6-node triangles, p about 1 for viscoplastic[^R0577]

# Related concepts

- [a posteriori error estimation](/process_design_simulation/posteriori-error-estimation.md)
- [remeshing](/process_design_simulation/remeshing.md)
- [mesh quality](/process_design_simulation/mesh-quality.md)

[^R0577]: Chapter 12: recent research topics - in Metal Forming Analysis (R.H. Wagoner, J.-L. Chenot) (2001), p. 14, 15, 16, 17, 18
