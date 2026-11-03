---
type: Operation
title: toolpath design
description: 'Toolpath design in metal spinning: how roller path choice controls wrinkling, fracture and attainable spinning ratio, and the current reliance on operator experience.'
tags:
- metal spinning
- toolpath
- roller path
- wrinkling
- process control
- spinning ratio
sources:
- id: R0411
  resource: /references/R0411.md
  title: A review of the mechanics of metal spinning
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Toolpath design in metal spinning concerns planning the roller path, which governs wrinkling, fracture and the attainable spinning ratio in conventional spinning. It remains largely based on operator experience rather than predictive mechanics. Current CAM tools mainly draw, visualise, check collisions and convert paths to CNC code [^R0411].

# Key facts

### Current practice
- Toolpath design in spinning is still largely an art obtained by practice; programming is left to operator experience [^R0411].
- The only recommendation available is to use involute toolpath geometry and adjust the offset between steps to vary the final product length [^R0411].

### Path geometry and passes
- Involute roller paths generate the lowest radial and tangential strains and stresses in the sheet compared with linear and quadratic paths [^R0411].
- The first pass determines the final thickness and is critical to avoid wrinkling and fracture [^R0411].
- Increasing the number of toolpasses reduces thinning of the sheet [^R0411].

### Control strategies
- Adaptive control by Dierig kept roller force constant but did not prevent wrinkling, so force should be varied during the process [^R0411].
- Fuzzy control with varying roller force (Reil) reduced thickness variation, and hence strain, by up to 21% compared with uncontrolled spinning [^R0411].
- Case-based reasoning with adaptive sequential optimisation (Ewers) covered 50% of the parameter space versus 10% for one-factor-at-a-time DOE and improved the process by about 37%, but needs a large database of experimental cases [^R0411].

### Process window
- The stable (failure-free) region of the process parameter space becomes small as the optimum workpiece quality is approached [^R0411].

# Equations
- $D_r = 0.1 D_0 + 120 \pm 60$ (mm): empirical roller diameter $D_r$ from initial blank diameter $D_0$ (Hayama 1989, survey-based) [^R0411].
- $r = (0.012\sim0.05) D_0$ (mm): empirical roller nose radius $r$ as a fraction of initial blank diameter $D_0$ [^R0411].
- $N = (9500\sim320000)/D_0$ (rpm): empirical mandrel speed $N$ for initial blank diameter $D_0$ in mm [^R0411].

# Practical guidance
- Use involute toolpath geometry and adjust the offset between steps to vary the final product length [^R0411].
- Vary roller force during the process rather than holding it constant, since constant force did not prevent wrinkling [^R0411].
- Give critical attention to the first pass, which sets final thickness and wrinkling/fracture risk [^R0411].
- Use more toolpasses to reduce sheet thinning [^R0411].

# Related concepts

- [metal spinning](/process_design_simulation/metal-spinning.md)
- [wrinkling](/quality_defects/wrinkling.md)
- [spinning ratio](/formability_failure/spinning-ratio.md)
- [roller nose radius](/tooling_equipment/roller-nose-radius.md)
- [flange wrinkling](/quality_defects/flange-wrinkling.md)
- [fracture](/formability_failure/fracture.md)

[^R0411]: A review of the mechanics of metal spinning (2010), p. 16, 18, 19
