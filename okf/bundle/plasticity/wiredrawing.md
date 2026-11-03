---
type: Process
title: wiredrawing
description: Wiredrawing is continuous cold drawing of wire or rod through converging conical dies, usually with capstans or a draw block supplying the pull, to reduce cross-section.
tags:
- wiredrawing
- cold forming
- die drawing
- reduction
- drawing force
- residual stress
aliases:
- wire drawing
sources:
- id: R0317
  resource: /references/R0317.md
  title: 'Applied Metal Forming: Including FEM Analysis'
- id: R0325
  resource: /references/R0325.md
  title: Metal forming processes (lecture slides)
- id: R0493
  resource: /references/R0493.md
  title: Mod-1 Lec-7 Sheet Metal Operations (Manufacturing Processes I)
- id: R0580
  resource: /references/R0580.md
  title: 'Chapter 9: steadystate forming problems - in Metal Forming Analysis (R.H. Wagoner, J.-L. Chenot)'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Wiredrawing is a cold forming process in which wire or rod is pulled through a converging conical die, often followed by a parallel bearing, to reduce its cross-section. It is usually performed continuously on multi-die machines, with capstans or a draw block providing the pulling force. Constancy of volume means the wire lengthens as its section shrinks. [^R0317][^R0317][^R0317][^R0493]

# Key facts

### Process and setup
- Wire is pulled through a conical die followed by a parallel bearing, which keeps the wire dimensions stable. [^R0317]
- Modern wiredrawing passes wire through many successive dies, up to about twenty for thin wire, with a capstan behind each die supplying the drawing force. [^R0317]
- Up to about 20 draw cells in sequence can produce fine wire continuously from thick wire. [^R0317]
- Wire is drawn from coils through 4 to 12 dies in continuous drawing. [^R0325]
- Wire sizes around 0.03 mm are handled by wire drawing, whereas bar drawing handles large diameter stock. [^R0325]
- Wire is cleaned and neutralized before drawing. [^R0493]
- The wire is lubricated, pulled through the die cavity and wound over a draw block. [^R0493]

### Reduction and lubrication
- Drawing reduction per step is usually kept below 20%. [^R0317]
- Reduction per pass is described by the reduction of area, and wire breaks must be avoided by stable drawing conditions. [^R0317][^R0317]
- Lubricant reduces friction, heat generation, energy consumption and die wear, and is important for process stability. [^R0317]
- Wire is soft-annealed when strain hardening has reduced ductility too much to draw further; multiple anneals may be needed for strongly hardening materials or large total reduction. [^R0317][^R0317]

### Deformation zone (alpha parameter, FEM)
- Normal industrial wiredrawing uses a reduction of 0.2 and a half cone die angle of 8 degrees, giving a low alpha parameter of about 2.4 and a more uniform strain across the wire. [^R0317]
- In normal wiredrawing the plastic zone forms a deformation cross confined inside the die cone; in 3D this appears as two oppositely oriented cones joined at their vertices (hourglass shape). [^R0317]
- An intermediate alpha of roughly 1 to 9 (Region 2) allows stable wiredrawing without chevron cracking, bulging, thinning, or localized surface deformation. [^R0317]
- A very small die angle with large reduction gives very homogeneous deformation but requires excessive drawing force; it is not recommended for industrial use except for producing large homogeneous strains for material testing. [^R0317]
- A high alpha (above about 9), from a steep die cone and small reduction, should be avoided: it localizes plastic deformation in the outer layers, causes bulging ahead of the die and thinning behind it, and raises core tensile stress. [^R0317]

### Residual stress and failure risk
- A 30% area reduction with a 4 degree die half-angle and Tresca friction factor 0.033 gave residual stresses that predicted wire lifetime in service. [^R0580]
- A badly designed case (10% reduction, 10 degree half-angle, friction 0.05) produced axial tensile stress up to 1600 MPa on the axis, negative hydrostatic pressure, and a risk of internal decohesion or cup-and-cone fracture. [^R0580][^R0580][^R0580][^R0580]
- In that badly designed case, equivalent strain was 0.28 at the surface and about 0.14 at the centre, showing heterogeneous deformation. [^R0580]

### Force
- Drawing force can be estimated with Siebel's drawing force equation; the total force includes friction on the die bearing. [^R0317][^R0317]

# Equations
- Ideal drawing stress: $\sigma_d = Y_f \ln\left(\frac{A_0}{A_f}\right)$, where $\sigma_d$ is the drawing stress, $Y_f$ the average flow stress, $A_0$ the initial area and $A_f$ the final area. [^R0325]
- Drawing force: $F = A_f \sigma_d$, where $F$ is the drawing force, $A_f$ the exit area and $\sigma_d$ the drawing stress. [^R0325]

# Practical guidance
- Keep reduction per step below about 20%. [^R0317]
- Use a lubricant to reduce friction, heat, energy use and die wear. [^R0317]
- Use a half cone die angle near 8 degrees with reduction near 0.2 for normal industrial drawing, keeping alpha roughly between 1 and 9. [^R0317][^R0317]
- Avoid steep die cones with small reductions (high alpha), and avoid very small die angles with large reductions for industrial use. [^R0317]
- Anneal when strain hardening has reduced ductility too much to continue drawing. [^R0317]

# Related concepts

- [drawing force](/process_design_simulation/drawing-force.md)
- [lubrication](/tribology/lubrication.md)
- [work hardening](/hardening_microstructure/work-hardening.md)
- [intermediate annealing](/hardening_microstructure/intermediate-annealing.md)
- [backpull](/tooling_equipment/backpull.md)
- [friction](/tribology/friction.md)
- [reduction ratio](/process_design_simulation/reduction-ratio.md)
- [damage parameter](/formability_failure/damage-parameter.md)
- [chevron cracking](/quality_defects/chevron-cracking.md)
- [contact pressure](/tribology/contact-pressure.md)
- [shear band](/formability_failure/shear-band.md)
- [drawing die](/tooling_equipment/drawing-die.md)

[^R0317]: Applied Metal Forming: Including FEM Analysis (2010), p. 38, 39, 397, 398, 436, 444, 466, 469, 472, 476, 477
[^R0325]: Metal forming processes (lecture slides) (), p. 42, 43, 44, 45
[^R0493]: Mod-1 Lec-7 Sheet Metal Operations (Manufacturing Processes I) (2009), p. 1, 2
[^R0580]: Chapter 9: steadystate forming problems - in Metal Forming Analysis (R.H. Wagoner, J.-L. Chenot) (2001), p. 22, 23, 25, 26
