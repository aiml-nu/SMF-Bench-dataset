---
type: Process
title: electromagnetic forming
description: Electromagnetic forming is a non-contact high-velocity process in which a pulsed magnetic field from a capacitor-discharged coil induces eddy currents that repel conductive workpieces.
tags:
- electromagnetic forming
- high-speed forming
- lorentz force
- eddy currents
- capacitor discharge
- sheet metal
sources:
- id: R0139
  resource: /references/R0139.md
  title: 'Chapter 17: Cold Forming Metal Sheet (Modern Metalworking)'
- id: R0358
  resource: /references/R0358.md
  title: Recent Developments and Trends in Sheet Metal Forming
- id: R0422
  resource: /references/R0422.md
  title: Applications and capabilities of explosive forming
- id: R0428
  resource: /references/R0428.md
  title: High-Velocity Metal Forming
- id: R0432
  resource: /references/R0432.md
  title: 'Electromagnetic forming: A review'
- id: R0443
  resource: /references/R0443.md
  title: Formability and Damage in Electromagnetically Formed AA5754 and AA6111
- id: R0444
  resource: /references/R0444.md
  title: Formability of steel sheet in high velocity impact
- id: R0498
  resource: /references/R0498.md
  title: Application of Electrohydraulic Forming for low volume and prototype parts
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Electromagnetic forming (EMF) uses Lorentz forces from a pulsed magnetic field to deform highly electrically conductive workpieces without mechanical contact or a working medium. A capacitor bank discharges through a coil, inducing opposing eddy currents that repel the workpiece. The process is used for tubes, hollow profiles and sheet, and its high strain rates can extend forming limits. [^R0432][^R0428][^R0444][^R0139]

# Key facts

### Process principle
- A capacitor bank charged to kilovolt levels discharges through a coil near the workpiece, inducing opposing eddy currents that repel it by the Lorentz effect. [^R0444]
- Very high coil currents create an intense magnetic field that makes the work collapse, compress, shrink or expand, depending on coil design and placement. [^R0139]
- Three main variants exist: compression or expansion (bulging) of tubes and hollow profiles, and forming of flat or preformed sheet using flat coils. [^R0432]
- Incremental and deep-drawing variants have been studied for sheet and tube parts. [^R0358][^R0432]
- A pulsed attractive Lorentz force can serve as a blank holder force. [^R0358]
- Stiffened grid-rib panels: forming depth is mainly governed by the force on the web, although force acts on both ribs and web. [^R0358]
- Two-step electromagnetic forming plus electromagnetic calibration reduced bending moment, springback and shape/dimensional errors; critical discharge voltages exist for both steps that minimise the die-fitting gap. [^R0358]
- Electromagnetic flanging of 2219 aluminium: uneven deformation is governed by the electromagnetic force and deformation region area, with die constraint acting indirectly. [^R0358]
- Electromagnetic deep drawing with radial Lorentz force augmentation on 1060-H24 aluminium: flange draw-in increases linearly with axial Lorentz discharge voltage and exponentially with radial Lorentz driving force. [^R0358]

### Process conditions and capability
- Typically 5 to 200 kJ is stored in a capacitor bank charged to 3000 to 30,000 V; peak currents of about 10^4 to 10^6 A are reached in tens of microseconds. [^R0428]
- Sheet strain rates are of order 10^3 per second, with velocities up to 300 m/s; workpieces can be accelerated above 100 m/s and stressed to several times the flow stress. [^R0358][^R0428]
- Sheet velocities above 100 m/s are routinely generated, and forces can greatly exceed those needed for plastic deformation. [^R0444]
- Tubes of about 3 mm to 2 m diameter and up to 5 mm wall thickness can be processed; sheet areas of 1e-4 to 0.02 m2 with thickness up to 5 mm can be formed. [^R0432]
- Forming energy can be dosed precisely to about 1%, giving high repeatability once the machine is adjusted. [^R0432]
- Increasing capacitor charging energy increases current and pressure maximum while rise time stays approximately the same, if machine, coil and workpiece are unchanged. [^R0432]
- Energy efficiency is low: deformation energy is typically at most about 20% of capacitor charging energy, and one source reports only 2%. [^R0432]
- Energy efficiency is comparable to electrohydraulic forming and uses the same capacitor bank equipment. [^R0428]

### Formability and part quality
- The forming limit of aluminium alloys can be raised by 10 to 14 percent, or 2 to 3-fold in other studies, compared with quasi-static loading. [^R0358]
- Due to extremely high velocities and strain rates, forming limits can be extended for several materials. [^R0432]
- EMF is less sensitive to localized necking than quasistatic forming, which in many cases extends forming limits. [^R0432]
- Electromagnetically formed 1 mm AA5754 into a conical die showed strains above the conventional forming limit diagram, whereas free-form EMF showed no significant formability gain. [^R0443]
- Parts show low springback, uniform strain distribution and good surface quality. [^R0358]
- Springback is significantly reduced compared with conventional quasistatic forming, which simplifies die design. [^R0432]

### Materials
- Electromagnetic forming works best with highly conductive workpieces; a rule of thumb is resistivity under 15 micro-ohm cm. [^R0444][^R0422]
- Suitable materials include copper, aluminium, mild steel, brass, precious metals and stainless steel. [^R0422]
- Highly conductive metals such as aluminum and copper are well suited; titanium and austenitic stainless steels are almost impossible to form directly and need a conductive driver plate. [^R0428]
- Less conductive materials can be formed if wrapped or coated with a highly conductive material. [^R0139]
- Limited mainly to aluminum alloys or mild steel because the blank must be well conductive. [^R0498]
- A higher system ringing frequency is needed for lower conductivity materials; low capacitance and low inductance favour higher ringing frequency. [^R0428]

### Coil design
- Most of the total system inductance should reside in the forming coil; more turns increase magnetic pressure but also inductance, which lowers peak current and ringing frequency. [^R0428]

### Applications and limitations
- Historically used in the late 1950s and a niche process mainly for axisymmetric parts; work later refocused on sheet forming. [^R0443]
- To date used almost exclusively to form crimped assemblies, where joint reproducibility and dimensional tolerance are the main reasons for choosing it. [^R0428]
- Used for joining, compressing/expanding tubes, forming and joining sheets, and cutting. [^R0432]
- Electromagnetic tube expansion of a 6061-O aluminum tube with a 6 kJ impulse was used in production at 240 pieces per hour with manual loading. [^R0428]
- Pressure drops quickly as the blank moves away from the coil, which limits the process to shallow or very smooth shapes. [^R0498]
- In electromagnetic incremental sheet forming, the birth-death element strategy for coil movement cannot be used when adjacent discharge regions overlap. [^R0358]
- EMF needs no lubricants and has no mechanical contact with the workpiece, making it environmentally friendly. [^R0358][^R0422]

# Equations
- Upper-bound magnetic pressure: $P_m=\frac{\mu_0 H^2}{2}$, where $P_m$ is magnetic pressure, $\mu_0$ is vacuum permeability and $H$ is magnetic field intensity. [^R0428]
- Practical magnetic pressure: $P_m=0.0063 H^2$, giving $P_m$ in MPa when $H$ is in kA/cm. [^R0428]
- Estimated peak discharge current: $I_{max}=V_0\sqrt{C/L}$, where $V_0$ is charge voltage, $C$ is bank capacitance and $L$ is total system inductance; valid for low circuit resistance. [^R0428]
- Stored energy: $E=\frac{CV^2}{2}$, where $E$ is energy, $C$ is capacitance and $V$ is voltage. [^R0428]

# Practical guidance
- Use a conductive driver plate for titanium and austenitic stainless steels. [^R0428]
- Place most of the system inductance in the forming coil, accepting that more turns raise magnetic pressure but lower peak current and ringing frequency. [^R0428]
- Use a higher ringing frequency (low capacitance and low inductance) for lower conductivity materials. [^R0428]
- Wrap or coat less conductive materials with a highly conductive material. [^R0139]

# Related concepts

- [lorentz force](/plasticity/lorentz-force.md)
- [electrohydraulic forming](/tooling_equipment/electrohydraulic-forming.md)
- [capacitor bank](/tooling_equipment/capacitor-bank.md)
- [eddy current](/process_design_simulation/eddy-current.md)
- [springback](/springback_residual/springback.md)
- [formability](/formability_failure/formability.md)
- [strain rate](/rate_temperature/strain-rate.md)
- [magnetic pressure](/plasticity/magnetic-pressure.md)
- [tool coil](/tooling_equipment/tool-coil.md)
- [high energy rate forming](/rate_temperature/high-energy-rate-forming.md)
- [bulging](/tooling_equipment/bulging.md)
- [hole flanging](/formability_failure/hole-flanging.md)

[^R0139]: Chapter 17: Cold Forming Metal Sheet (Modern Metalworking) (), p. 14
[^R0358]: Recent Developments and Trends in Sheet Metal Forming (2020), p. 22, 23, 24, 25
[^R0422]: Applications and capabilities of explosive forming (2002), p. 4
[^R0428]: High-Velocity Metal Forming (2006), p. 7, 8, 9, 10, 11
[^R0432]: Electromagnetic forming: A review (2011), p. 1, 2, 3, 11, 12, 14
[^R0443]: Formability and Damage in Electromagnetically Formed AA5754 and AA6111 (2004), p. 2, 5
[^R0444]: Formability of steel sheet in high velocity impact (2005), p. 2
[^R0498]: Application of Electrohydraulic Forming for low volume and prototype parts (2018), p. 2, 3
