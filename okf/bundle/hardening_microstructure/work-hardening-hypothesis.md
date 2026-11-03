---
type: Model
title: work hardening hypothesis
description: The work hardening hypothesis states that for monotonic loading, flow stress depends only on the plastic work per unit volume, not on the stress path.
tags:
- work hardening
- flow stress
- plastic work
- monotonic loading
- stress path
- hardening hypothesis
sources:
- id: R0412
  resource: /references/R0412.md
  title: Mechanics of Sheet Metal Forming (NPTEL course playlist, NOC)
- id: R0559
  resource: /references/R0559.md
  title: 2 Sheet deformation processes - in Mechanics of Sheet Metal Forming, 2nd ed. (Z. Marciniak, J.L. Duncan, S.J. Hu)
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
The work hardening hypothesis states that flow stress depends only on the plastic work done during a process. For monotonic processes, two processes with equal plastic work per unit volume give the same flow stress regardless of stress path. The hypothesis does not hold when strain path reversal occurs[^R0559].

# Key facts

### Core statement
- Flow stress increases with the amount of plastic work done during a process[^R0412].
- For monotonic processes, two processes with the same plastic work per unit volume have the same flow stress at the end, regardless of stress path[^R0412][^R0559].

### Limitations
- The hypothesis does not hold for processes with strain path reversal, where flow stress cannot be predicted by simple theory[^R0559].

# Equations
- Plastic work per unit volume in principal components: $w=\int(\sigma_1 d\varepsilon_1+\sigma_2 d\varepsilon_2+\sigma_3 d\varepsilon_3)$, where $\sigma_i$ are principal stresses and $d\varepsilon_i$ are principal strain increments[^R0412].
- Plastic work per unit volume as effective quantities: $W_{vol}=\int_0^{\varepsilon}\bar\sigma\,d\bar\varepsilon$, where $\bar\sigma$ is effective stress, $\bar\varepsilon$ is effective strain, and $\varepsilon$ is the upper limit of effective strain[^R0559].

# Related concepts

- [effective strain](/plasticity/effective-strain.md)
- [flow stress](/plasticity/flow-stress.md)
- [plastic work](/hardening_microstructure/plastic-work.md)
- [effective stress](/plasticity/effective-stress.md)

[^R0412]: Mechanics of Sheet Metal Forming (NPTEL course playlist, NOC) (2024), p. 69, 70, 71
[^R0559]: 2 Sheet deformation processes - in Mechanics of Sheet Metal Forming, 2nd ed. (Z. Marciniak, J.L. Duncan, S.J. Hu) (2002), p. 12, 14
