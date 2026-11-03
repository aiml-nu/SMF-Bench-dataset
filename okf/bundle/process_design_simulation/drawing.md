---
type: Process
title: drawing
description: Drawing is a sheet forming process that stretches a flat blank into a hollow shape, and a wire or bar drawing process that pulls stock through a die to reduce its cross section.
tags:
- sheet metal
- deep drawing
- blank holder
- wire drawing
- press energy
- forming
sources:
- id: R0132
  resource: /references/R0132.md
  title: 'Mechanics of Sheet Metal Forming, Week 3 Lecture 6: Sheet Deformation in Plane Stress'
- id: R0150
  resource: /references/R0150.md
  title: Metal stamping (Lecture 2)
- id: R0485
  resource: /references/R0485.md
  title: '2.008 (S25) Lecture 20: Metal Deforming: Forging, Extrusion, Sheet Metal: Processes and Equipment'
- id: R0490
  resource: /references/R0490.md
  title: Roll Forming Handbook
- id: R0541
  resource: /references/R0541.md
  title: 'The energy requirements and environmental impacts of sheet metal forming: An analysis of five forming processes'
- id: R0580
  resource: /references/R0580.md
  title: 'Chapter 9: steadystate forming problems - in Metal Forming Analysis (R.H. Wagoner, J.-L. Chenot)'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
In sheet forming, drawing forms a flat sheet into a hollow or concave shape such as a cup by stretching the metal [^R0150]. A blank holder restrains the sheet flow during the process [^R0541]. In bar and wire work, drawing pulls stock through a die to reduce its cross section, and the limits are set by the drawing force and the exit stress [^R0485][^R0580].

# Key facts

### Sheet drawing: deformation and quality
- Drawing has beta = -1, equal and opposite principal strains, and zero thickness strain, so the thickness stays constant [^R0132].
- Drawing is observed in the flange region of a deep drawn cup, where work hardening is gradual [^R0132].
- Drawing involves minimal thinning because the blank periphery is drawn in rather than rigidly clamped, but the part periphery usually needs trimming [^R0541].
- A blank holder restrains sheet flow to prevent wrinkling and helps minimize springback as the blank is drawn into the female die cavity [^R0541].
- The blank holder is needed to avoid wrinkling around the drawn pattern, and the material needs sufficient ductility and strength to avoid cracks [^R0490].
- Drawing is very seldom applied to roll formed products and is usually performed before roll forming, requiring drawing quality starting material [^R0490].

### Sheet drawing: geometry
- Drawn parts should have bottom corner radii of at least 4 times the stock thickness [^R0150].
- Corner radii of rectangular drawn boxes should be at least 0.25 times the depth of draw [^R0150].
- Tapered or flanged shells cost more than straight cylindrical shells and should be avoided where possible [^R0150].

### Sheet drawing: energy and press
- Drawing has the smallest electricity requirement for the press of the technologies studied, and large CED reductions likely come from material efficiency rather than press energy efficiency [^R0541].
- Press electricity for drawing was 1.2 kWh per part in the case study and is independent of forming force for a given hydraulic press [^R0541].
- Mechanical drawing presses consume about 0.1-0.2 kWh per part, while a hydraulic single-action press used for prototyping needed 1.2 kWh per stroke [^R0541]. These figures are reported for different press types and are not in conflict.
- In the drawing case study baseload power was 19 kW and the power factor was only 0.5 during most of the forming process [^R0541].
- For drawing at low volumes, the die-set is a large energy burden; switching from drawing to ISF saves CED at small part numbers [^R0541].

### Wire and bar drawing
- Drawing increases material strength and bar straightness, though further straightening is often needed; it can be done hot or at room temperature where strain hardening is higher [^R0580].
- Limiting factors in drawing are the drawing force, internal or external defect onset, and final residual stress levels [^R0580].
- The workpiece enters with diameter D_in and velocity v_in and exits with diameter D_out and velocity v_out, with force F_out and stress sigma_out applied at the exit [^R0485].

# Equations
- Beta = -1 for drawing, with principal strains $\varepsilon_1=-\varepsilon_2$ and thickness strain $\varepsilon_3=0$ so that the thickness $t$ stays constant [^R0132].
- Wire/bar drawing exit state: $D_{out}$ is the exit diameter, $v_{out}$ the exit velocity, $F_{out}$ the exit force and $\sigma_{out}$ the exit stress [^R0485].

# Practical guidance
- Use a blank holder to prevent wrinkling and reduce springback in drawn parts [^R0541][^R0490].
- Make bottom corner radii at least 4 times the stock thickness and rectangular box corner radii at least 0.25 times the depth of draw [^R0150].
- Avoid tapered or flanged shells where possible because they cost more than straight cylindrical shells [^R0150].
- Use a material with sufficient ductility and strength and drawing-quality starting stock when drawing is done before roll forming [^R0490].
- For low-volume drawing, consider the die-set energy burden, since switching to ISF saves CED at small part numbers [^R0541].

# Related concepts

- [extrusion](/process_design_simulation/extrusion.md)
- [blank holder](/tooling_equipment/blank-holder.md)
- [strain path](/formability_failure/strain-path.md)
- [thickness strain](/formability_failure/thickness-strain.md)
- [flange wrinkling](/quality_defects/flange-wrinkling.md)
- [sheet thickness](/quality_defects/sheet-thickness.md)
- [forming](/formability_failure/forming.md)
- [reduction of area](/tooling_equipment/reduction-of-area.md)
- [embossing](/formability_failure/embossing.md)
- [die mass](/economics_sustainability/die-mass.md)
- [press electricity](/economics_sustainability/press-electricity.md)
- [cumulative energy demand](/economics_sustainability/cumulative-energy-demand.md)

[^R0132]: Mechanics of Sheet Metal Forming, Week 3 Lecture 6: Sheet Deformation in Plane Stress (), p. 9
[^R0150]: Metal stamping (Lecture 2) (), p. 1, 11
[^R0485]: 2.008 (S25) Lecture 20: Metal Deforming: Forging, Extrusion, Sheet Metal: Processes and Equipment (2025), p. 21
[^R0490]: Roll Forming Handbook (2005), p. 7
[^R0541]: The energy requirements and environmental impacts of sheet metal forming: An analysis of five forming processes (2017), p. 2, 4, 10, 13, 17, 19
[^R0580]: Chapter 9: steadystate forming problems - in Metal Forming Analysis (R.H. Wagoner, J.-L. Chenot) (2001), p. 21
