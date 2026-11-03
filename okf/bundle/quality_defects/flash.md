---
type: Phenomenon
title: flash
description: Excess material squeezed out through the narrow gap between die halves in closed-die forging, which fills the die but must later be trimmed as waste.
tags:
- forging
- closed-die
- flash
- trimming
- material-waste
- gutter-design
sources:
- id: R0317
  resource: /references/R0317.md
  title: 'Applied Metal Forming: Including FEM Analysis'
- id: R0325
  resource: /references/R0325.md
  title: Metal forming processes (lecture slides)
- id: R0485
  resource: /references/R0485.md
  title: '2.008 (S25) Lecture 20: Metal Deforming: Forging, Extrusion, Sheet Metal: Processes and Equipment'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Flash is the excess material that is forced out through the narrow flash gap between die halves in closed-die forging, after the die impression is filled. It ensures complete die filling and is trimmed off afterwards [^R0317]. Its pressure build-up is controlled by gutter and flash land design [^R0325].

# Key facts

### Formation and trimming
- Excess material flows through a narrow flash gap after the die impression is filled and is trimmed off afterwards [^R0317].
- Flash is handled as a design-for-forming consideration at the parting line of closed-die parts [^R0485].
- Flash pressure build-up is controlled by proper design of the gutter and flash land [^R0325].

### Thickness and filling
- A flash thickness of about 5 mm was usable for the standard preform while still filling the die; thicker flash led to incomplete filling [^R0317].

### Shape
- Friction changes the flash contour from nearly rectangular (frictionless) to a rounder shape for friction factors between 0 and 0.6 [^R0317].

### Material waste
- Reducing flash below about 5% of total workpiece material is usually difficult because forging conditions vary over production time [^R0317].
- Industrial forging is reasonably optimised for material waste when flash is 5-15% of material use; above 15% there is usually potential for significant savings [^R0317].

# Practical guidance
- Control flash pressure through proper gutter and flash land design [^R0325].
- Keep flash thickness within the usable range; thicker flash led to incomplete filling in the reported case [^R0317].
- Flash fractions below about 5% are usually difficult to reach reliably; fractions above 15% indicate potential for significant material savings [^R0317].

# Related concepts

- [parting line](/tooling_equipment/parting-line.md)
- [closed-die forging](/process_design_simulation/closed-die-forging.md)
- [preform shape optimisation](/economics_sustainability/preform-shape-optimisation.md)
- [friction factor](/tribology/friction-factor.md)
- [flash gap geometry](/tooling_equipment/flash-gap-geometry.md)
- [die filling](/process_design_simulation/die-filling.md)
- [impression die forging](/plasticity/impression-die-forging.md)
- [forging](/process_design_simulation/forging.md)

[^R0317]: Applied Metal Forming: Including FEM Analysis (2010), p. 290, 314, 320, 321
[^R0325]: Metal forming processes (lecture slides) (), p. 18
[^R0485]: 2.008 (S25) Lecture 20: Metal Deforming: Forging, Extrusion, Sheet Metal: Processes and Equipment (2025), p. 23
