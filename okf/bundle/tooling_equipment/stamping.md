---
type: Process
title: stamping
description: Stamping is a general term for press-based cold forming and cutting operations that shape sheet metal blanks between a punch and die.
tags:
- sheet metal
- stamping
- press forming
- tooling
- yield
- die forming
sources:
- id: R0139
  resource: /references/R0139.md
  title: 'Chapter 17: Cold Forming Metal Sheet (Modern Metalworking)'
- id: R0150
  resource: /references/R0150.md
  title: Metal stamping (Lecture 2)
- id: R0151
  resource: /references/R0151.md
  title: Sheet Metal Forming (2.810 lecture 6)
- id: R0173
  resource: /references/R0173.md
  title: An Engineers' Guide to Sheet Metal Bending
- id: R0226
  resource: /references/R0226.md
  title: 'Sheet Metal Fabrication: Process, Hazards, and Safe Work Practices'
- id: R0412
  resource: /references/R0412.md
  title: Mechanics of Sheet Metal Forming (NPTEL course playlist, NOC)
- id: R0531
  resource: /references/R0531.md
  title: Analysis of aluminum in auto body designs and its strategic implications for the aluminum industry
- id: R0535
  resource: /references/R0535.md
  title: Assessing the potential of yield improvements, through process scrap reduction, for energy and CO2 abatement in the steel and aluminium sectors
- id: R0536
  resource: /references/R0536.md
  title: 'A sustainability point of view on sheet metal forming operations: material wasting and energy consumption in incremental forming and stamping processes'
- id: R0540
  resource: /references/R0540.md
  title: Yield improvement opportunities for manufacturing automotive sheet metal components
- id: R0543
  resource: /references/R0543.md
  title: Scrap, carbon and cost savings from the adoption of flexible nested blanking
- id: R0561
  resource: /references/R0561.md
  title: 4 Simplified stamping analysis - in Mechanics of Sheet Metal Forming, 2nd ed. (Z. Marciniak, J.L. Duncan, S.J. Hu)
- id: R0572
  resource: /references/R0572.md
  title: Index - in Mechanics of Sheet Metal Forming, 2nd ed. (Z. Marciniak, J.L. Duncan, S.J. Hu)
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Stamping is a general term for many press forming operations, divided into cutting and forming operations that can share one machine [^R0139]. It is press working of sheet metal by cold-working operations such as cutting, bending and drawing, performed between a punch and die [^R0139][^R0150]. The process forms blanks into parts, and the blank must be larger than the final part so tooling can grip it [^R0543][^R0535].

# Key facts

### Process and tooling
- Cutting and forming stamping operations can both be done on the same machine with only minor modifications [^R0139].
- A stamping die set consists of a punch (smaller upper member) and a die (larger lower member); the punch is smaller than the die by the punch-die clearance, which depends on material type, thickness and operation [^R0150].
- Stamping sheet is stretched over each convex tool surface rather than compressed between matching dies as in forging, with plane stress usually assumed [^R0561].
- In stamping with a draw die, the blank edges are clamped by a binder or blank-holder in one press action, and the sheet is drawn inwards against friction while being stretched over the punch [^R0561].
- Most autobody parts are first formed in a double-acting press with separate clamping and punch actions, and secondary forming and blanking follow in later presses [^R0561].
- Auto body stamping lines include forming dies, a trimming station and a flanging station [^R0151].
- Automotive body panels typically use 3 to 5 forming dies each, with prototype dies costing about 50,000 dollars [^R0151].
- Stamping uses custom tooling costing from about 250 USD up to 100,000 USD or more [^R0173].
- Stamping is used with spot welding to manufacture unibody structures and requires expensive dedicated equipment [^R0531].

### Materials and thickness
- Most stamping is performed on stock thickness of about 1.3 mm to 9.5 mm, while overall wall thickness ranges from about 0.025 mm to about 20 mm [^R0150].
- Cold stamping is typically used for light weight materials such as aluminium alloys, while hot stamping at elevated temperature is used for high strength steels and ultra high strength steels [^R0412].
- Recycling of aluminum scrap is common practice in aluminum stamping plants [^R0531].

### Part capability
- Stamped parts generally have uniform wall thickness and can incorporate springs, snap-fits and folding tabs, reducing part count and fasteners [^R0150].
- Stamping is mainly a stretching deformation and can produce parts such as bumpers, roof rails and B pillars that cannot be made by simple bending or folding [^R0412].
- Stamping is ideal for mass production of uniform parts because the die shapes the metal with high precision [^R0226].
- Stamping offers tighter tolerances of ±0.05 to ±0.10 mm [^R0173].
- Complex geometries need larger addendum and blank holder surfaces to form without failure, so they have greater yield losses [^R0540].

### Production rate and cost
- Conventional drawing and stamping produce about 20 to 1000 parts per hour [^R0151].
- Stamping is generally more cost-effective than CNC bending above roughly 100s to 1,000s of units because bends are made in one pass with progressive dies [^R0173].
- The example stamping line is a tandem line of five presses with a line rate of 425 parts/hr, two workers per press line, and a press line power requirement of 150 kW [^R0531].
- Stamping inputs in the example include a 1.0% stamping reject rate, a draw radius minimum of 10 mm, a maximum draw depth of 100 mm, and a lot size of 20000 parts [^R0531].
- The example uses a double action press of 1600 metric tons and a single action press of 100 metric tons, with a press bed of 1220 mm by 2438 mm [^R0531].
- Automation level in the example is set to 2 (semi-automated), and in a tandem line the line time required is about 15% of the available line time [^R0531].

### Energy, yield and emissions
- Stamping energy was found to be insensitive to shape change, with a saving of about 35% from 1.5 mm to 1 mm sheet thickness and about 70% from AA-5754 to AA-1050 [^R0536].
- Stamping required far less deformation energy than SPIF for the same parts, while SPIF used less material per part in one study [^R0536].
- Stamping yield was 68-72% in the case studies, the lowest of the forming steps [^R0535].
- Stamping emissions were estimated at 0.07 t CO2 per tonne of output, with a forming yield of about 71% [^R0543].
- For the case study vehicle about 75% of yield losses occur after the stamping operation and total sheet utilisation is 45% [^R0540][^R0540].
- Stamping scrap is made of blank holder, draw bead and addendum material that together control material flow and improve formability and quality [^R0540][^R0540].
- Stamping losses arise from material needed for the press to grip the blank and from addendum material formed to prevent wrinkling or tearing, which is later removed [^R0543].
- Material flow into the die cavity drives the process and localized thinning occurs [^R0536].
- Contact pressure and friction between sheet and tool surfaces affect the stress state and force [^R0572].

# Equations
- Deformation energy is the area under the punch load versus stroke curve: $E = \int_0^{s} F(s)\,ds$, where $E$ is deformation energy, $F(s)$ is punch load and $s$ is stroke [^R0536].

# Practical guidance
- Blanks must be larger than the final part so the tooling can grip them, which causes large yield losses that should be considered in material planning [^R0535][^R0543].

# Related concepts

- [blanking](/tooling_equipment/blanking.md)
- [blank holder force](/tooling_equipment/blank-holder-force.md)
- [draw bead](/tooling_equipment/draw-bead.md)
- [tooling cost](/economics_sustainability/tooling-cost.md)
- [deep drawing](/process_design_simulation/deep-drawing.md)
- [contact pressure](/tribology/contact-pressure.md)
- [blank holder](/tooling_equipment/blank-holder.md)
- [addendum surface](/process_design_simulation/addendum-surface.md)
- [friction](/tribology/friction.md)
- [cold forming](/plasticity/cold-forming.md)
- [draw press operation](/tooling_equipment/draw-press-operation.md)
- [piercing](/tooling_equipment/piercing.md)

[^R0139]: Chapter 17: Cold Forming Metal Sheet (Modern Metalworking) (), p. 3
[^R0150]: Metal stamping (Lecture 2) (), p. 1, 2
[^R0151]: Sheet Metal Forming (2.810 lecture 6) (2015), p. 4, 7
[^R0173]: An Engineers' Guide to Sheet Metal Bending (), p. 10, 11, 12, 13
[^R0226]: Sheet Metal Fabrication: Process, Hazards, and Safe Work Practices (), p. 4
[^R0412]: Mechanics of Sheet Metal Forming (NPTEL course playlist, NOC) (2024), p. 102
[^R0531]: Analysis of aluminum in auto body designs and its strategic implications for the aluminum industry (2001), p. 26, 28, 75, 78
[^R0535]: Assessing the potential of yield improvements, through process scrap reduction, for energy and CO2 abatement in the steel and aluminium sectors (2011), p. 4, 10
[^R0536]: A sustainability point of view on sheet metal forming operations: material wasting and energy consumption in incremental forming and stamping processes (2012), p. 10, 11, 12, 13, 14
[^R0540]: Yield improvement opportunities for manufacturing automotive sheet metal components (2017), p. 20, 22, 23, 46, 48, 49, 51
[^R0543]: Scrap, carbon and cost savings from the adoption of flexible nested blanking (2019), p. 1, 2
[^R0561]: 4 Simplified stamping analysis - in Mechanics of Sheet Metal Forming, 2nd ed. (Z. Marciniak, J.L. Duncan, S.J. Hu) (2002), p. 1, 2
[^R0572]: Index - in Mechanics of Sheet Metal Forming, 2nd ed. (Z. Marciniak, J.L. Duncan, S.J. Hu) (2002), p. 2, 3
