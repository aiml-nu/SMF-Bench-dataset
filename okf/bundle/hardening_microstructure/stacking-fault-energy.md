---
type: Property
title: stacking fault energy
description: Stacking fault energy (SFE) is the energy per area of stacking faults, a material property that controls dislocation dissociation, cross slip, climb, twinning and the choice of deformation mode.
tags:
- stacking fault energy
- dislocation
- twinning
- cross slip
- austenite
- fcc metals
sources:
- id: R0003
  resource: /references/R0003.md
  title: Developing a physics-based model within a crystal plasticity finite element framework to analyze texture evolution and deformation heterogeneity in dual-phase steel materials
- id: R0110
  resource: /references/R0110.md
  title: Static Recovery of a Clad Aluminum Alloy After Cold Rolling
- id: R0111
  resource: /references/R0111.md
  title: Deformation Microstructure and Recovery
- id: R0371
  resource: /references/R0371.md
  title: Strain Hardening in Aerospace Alloys
- id: R0373
  resource: /references/R0373.md
  title: Phase Transformation and Strain Hardening Mechanisms in Advanced Engineering Steels
- id: R0416
  resource: /references/R0416.md
  title: 'Superior light metals by texture engineering: Optimized aluminum and magnesium alloys for automotive applications'
- id: R0422
  resource: /references/R0422.md
  title: Applications and capabilities of explosive forming
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Stacking fault energy (SFE) is the energy per unit area of stacking faults in a crystal. It is a material property that governs whether full dislocations dissociate into partials, which in turn controls cross slip, climb and recovery. In austenite it also determines whether deformation proceeds by slip, mechanical twinning or epsilon martensite formation.

# Key facts

### Deformation mode
- As SFE increases, the dominant deformation mode shifts from epsilon martensite formation to twinning and then to slip [^R0373]
- Austenitic stainless steels with SFE below 20 mJ/m2 favour epsilon martensite formation [^R0373]
- Strain-induced epsilon martensite occurs when SFE is below about 18 mJ/m2, while mechanical twinning forms between about 12 and 35 mJ/m2, giving an overlap where both can appear together [^R0373]
- Mechanical twins form in austenite when SFE is roughly 20 to 40 mJ/m2 [^R0373]
- Low SFE austenite favours twinning and strain-induced martensite [^R0373]
- A high density of stacking faults in nano-grained austenite is a precursor to mechanical twinning [^R0373]
- Within the twinning range, increasing SFE delays twin kinetics because perfect dislocations dissociate less readily; above a high threshold in high Mn steel, microbands rather than twins form [^R0373]
- In Olson-Cohen kinetics the twinning rate parameter m increases as SFE decreases [^R0373]
- Stacking fault energy controls dislocation behaviour and twin nucleation in shocked metals [^R0422]

### Dislocation behaviour and recovery
- At high SFE, such as in Al and Fe, dislocations appear as full dislocations that climb and cross slip easily, so significant recovery occurs during deformation and annealing [^R0111]
- At low SFE, such as in Cu-Zn brass and Fe-Mn austenitic steel, partial dislocations must constrict thermally, so dislocation network recovery is slow [^R0111]
- At very low SFE, as in Ag and many Cu alloys, deformation twinning supplements slip and dynamic recovery is suppressed by low dislocation mobility [^R0111]
- Low SFE suppresses dislocation mobility [^R0373]
- Low SFE promotes wide stacking faults, rapid strain hardening and twinning, as seen in austenitic stainless steels and cobalt alloys [^R0371]
- At high SFE (above about 70 mJ/m2) dislocations cross-slip readily and form cell-like arrays, prominent in shock-loaded nickel [^R0422]
- As alloying lowers SFE, cross slip is impeded and dislocations form planar arrays with extended stacking faults on {111} planes of fcc metals [^R0422]

### Texture and formability
- SFE controls ease of cross slip and twinning, and thereby deformation texture in fcc metals; high values favour copper-type texture and low values favour brass-type texture [^R0110]
- Aluminium alloys have very high SFE, which allows cross slip and improves formability in cold deformation and cryogenic ductility [^R0371]

### Reference values and material examples
- Aluminium has an SFE of 166 mJ/m2, which makes recovery important in aluminium [^R0110]
- Aluminium raises SFE while silicon lowers it in high-Mn steels [^R0373]
- The Cu-bearing austenitic stainless steel investigated has an SFE estimated at about 17 mJ/m2 at room temperature by the Brofman-Ansell and de Bellefon equations; copper, which these equations ignore, likely raises the real value [^R0373]
- For alpha-iron the SFE input in the model is 80 mJ/m2 [^R0003]
- Adding yttrium to magnesium significantly decreases intrinsic SFE, which promotes pyramidal slip activation at room temperature [^R0416]

# Practical guidance
- Lowering SFE promotes non-basal slip in hcp metals [^R0416]
- For a material input to a cross-slip barrier model, SFE is used directly as the controlling parameter [^R0003]

# Equations
- No explicit equations were given in the source notes. The Brofman-Ansell and de Bellefon relations are referenced but their form is not provided in the notes.

# Related concepts

- [twinning-induced plasticity](/hardening_microstructure/twinning-induced-plasticity.md)
- [cross slip](/hardening_microstructure/cross-slip.md)
- [deformation twinning](/hardening_microstructure/deformation-twinning.md)
- [transformation-induced plasticity](/hardening_microstructure/transformation-induced-plasticity.md)
- [static recovery](/hardening_microstructure/static-recovery.md)
- [rolling texture](/hardening_microstructure/rolling-texture.md)
- [dynamic recovery](/hardening_microstructure/dynamic-recovery.md)
- [recovery](/hardening_microstructure/recovery.md)
- [strain hardening](/hardening_microstructure/strain-hardening.md)
- [twinning](/hardening_microstructure/twinning.md)
- [mechanical twinning](/hardening_microstructure/mechanical-twinning.md)
- [strain induced martensite transformation](/hardening_microstructure/strain-induced-martensite-transformation.md)

[^R0003]: Developing a physics-based model within a crystal plasticity finite element framework to analyze texture evolution and deformation heterogeneity in dual-phase steel materials (2023), p. 49
[^R0110]: Static Recovery of a Clad Aluminum Alloy After Cold Rolling (2011), p. 21, 30
[^R0111]: Deformation Microstructure and Recovery (2020), p. 9, 15
[^R0371]: Strain Hardening in Aerospace Alloys (2015), p. 9, 10
[^R0373]: Phase Transformation and Strain Hardening Mechanisms in Advanced Engineering Steels (2021), p. 24, 30, 31, 33, 39, 40, 75, 76, 77, 150
[^R0416]: Superior light metals by texture engineering: Optimized aluminum and magnesium alloys for automotive applications (2013), p. 13
[^R0422]: Applications and capabilities of explosive forming (2002), p. 21
