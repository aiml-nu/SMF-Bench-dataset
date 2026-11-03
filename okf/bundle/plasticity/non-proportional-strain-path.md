---
type: Phenomenon
title: non-proportional strain path
description: Forming paths in which the strain ratio or loading direction changes between steps or during the process, affecting formability and final stress and strain states.
tags:
- strain path
- non-proportional loading
- multi-step forming
- formability
- incremental forming
- tube expansion
sources:
- id: R0300
  resource: /references/R0300.md
  title: Path-dependent plasticity and 3D discrete forming
- id: R0550
  resource: /references/R0550.md
  title: Tube and Sheet Metal Forming Processes and Applications (ed. G. Centeno)
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Non-proportional strain paths are forming sequences in which the strain ratio changes between steps or the strain path changes direction during forming. Such paths can make a part feasible that cannot be formed in a single step, and they change the final stress and strain state of the product [^R0300][^R0550]. In incremental tube expansion with a moving hemispherical tool, the path is cyclic and oscillates between shearing and biaxial stretching [^R0550].

# Key facts

### Formability and geometry
- A 0.2 mm steel sheet formed into a parabolic geometry in a single step cracked, while the same shape formed without defects using a sequence of non-proportional loading paths [^R0300].
- Products with identical outer geometry but made along different loading paths end with different final stress and strain distributions [^R0300].

### Strain ratio evolution
- In the two-way sample the major-to-minor strain ratio increases continuously, whereas in the one-way sample it passes through a minimum halfway through the process; final strain ratios are about the same [^R0300].
- The final thickness at the centre of the one-way manufactured sample is smaller than that of the two-way manufactured workpiece [^R0300].

### Lifetime
- Multi-step paths with different intermediate deformations may significantly enhance the lifetime of parts under cyclic or thermal loads [^R0300].

### Tube forming comparison
- Tube expansion with a rigid tapered conical punch gives near-proportional strain paths, whereas incremental tube expansion gives non-proportional, cyclic paths oscillating from shearing to biaxial stretching [^R0550].

### Characterization
- Full characterization of cyclic non-proportional paths in incremental tube forming requires finite element modelling; strain measurements only give static results at stage ends [^R0550].

# Practical guidance
- Consider multi-step paths with different intermediate deformations when the part must withstand cyclic or thermal loads, since this may significantly enhance lifetime [^R0300].
- For incremental tube forming, use finite element modelling to characterize cyclic non-proportional paths, because strain measurements alone only give static results at stage ends [^R0550].

# Related concepts

- [formability limit](/formability_failure/formability-limit.md)
- [forming limit diagram](/formability_failure/forming-limit-diagram.md)
- [major strain](/plasticity/major-strain.md)
- [minor strain](/plasticity/minor-strain.md)
- [sheet thickness reduction](/quality_defects/sheet-thickness-reduction.md)
- [fracture forming limit](/formability_failure/fracture-forming-limit.md)
- [stress triaxiality](/formability_failure/stress-triaxiality.md)
- [incremental tube expansion](/formability_failure/incremental-tube-expansion.md)

[^R0300]: Path-dependent plasticity and 3D discrete forming (2005), p. 2, 3
[^R0550]: Tube and Sheet Metal Forming Processes and Applications (ed. G. Centeno) (2022), p. 56, 57
