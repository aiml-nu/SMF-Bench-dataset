---
type: Operation
title: joggling
description: Joggling is forming an offset (Z-shaped bend pair) in a sheet or part so that an overlapping member can sit flush, keeping a smooth joint or splice surface.
tags:
- sheet metal
- joggling
- offset bend
- forming
- titanium
- allowance
sources:
- id: R0192
  resource: /references/R0192.md
  title: 'Chapter 4: Aircraft Metal Structural Repair (Aviation Maintenance Technician Handbook - Airframe)'
- id: R0213
  resource: /references/R0213.md
  title: 'Metal Bending 101: A Guide To Precision Sheet Bending'
- id: R0426
  resource: /references/R0426.md
  title: Forming of Titanium and Titanium Alloys
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Joggling forms an offset in a part so that it clears a mating sheet while the joint or splice surface stays smooth. It is made with two parallel bends in opposite directions at the same angle, producing a Z-shaped offset that places the joggled section in-plane with adjacent material [^R0426][^R0213]. Joggles may be formed cold for shallow offsets or hot for deeper ones [^R0426].

# Key facts

### Geometry
- The joggle angle is generally less than 45 degrees [^R0426].
- The joggle offset is usually equal to the sheet thickness, allowing flush overlaps for fasteners or welding [^R0213].
- A joggle can be formed in one stroke with a joggle tool or in two separate bending steps [^R0213].

### Allowance and length
- The rule of thumb for joggle allowance is four times the material thickness; it can be up to 12 times for extrusions [^R0192].
- 90 degree joggles need slightly more than four times thickness of allowance [^R0192].
- An extra 1/16 inch is added to joggle length to ensure clearance for the overlapped part [^R0192].

### When to use elevated temperature
- Joggles with radii smaller than the minimum bend radius at room temperature, or with length-to-depth ratios below about 6 to 1, are more successfully formed at elevated temperature [^R0426].
- Annealed titanium alloys are joggled at 315 to 425 C (600 to 800 F); heat treated alloys are joggled at or near their aging temperature [^R0426].

### Titanium example
- For annealed Ti-6Al-4V up to 2.29 mm thick, room-temperature joggles need a minimum bend radius of 2.5t and a joggle depth no more than 8D, with minimum length 6D [^R0426].

# Equations
- Joggle allowance: $L_a \approx 4t$, where $L_a$ is the allowance added to the joggle length and $t$ is the material thickness [^R0192].
- Extrusion allowance upper bound: $L_a \le 12t$, where $t$ is the material thickness [^R0192].
- Joggle offset: $h \approx t$, where $h$ is the offset depth and $t$ is the sheet thickness [^R0213].
- Length-to-depth check for room-temperature forming: $L/h \gtrsim 6$, where $L$ is joggle length and $h$ is joggle depth [^R0426].

# Practical guidance
- Preform at room temperature, then hot size (set) the joggle in a heated die, normally under conditions that also stress relieve or age the metal [^R0426].
- Use elevated-temperature joggling when the radius is below the room-temperature minimum or the length-to-depth ratio is below about 6 to 1 [^R0426].
- Allow about four times the thickness in joggle allowance (more for extrusions) and add 1/16 inch to joggle length for overlap clearance [^R0192].

# Related concepts

- [form block](/tooling_equipment/form-block.md)
- [springback](/springback_residual/springback.md)
- [z-bend](/process_design_simulation/z-bend.md)
- [minimum bend radius](/formability_failure/minimum-bend-radius.md)
- [hot sizing](/rate_temperature/hot-sizing.md)
- [stress relieving](/hardening_microstructure/stress-relieving.md)

[^R0192]: Chapter 4: Aircraft Metal Structural Repair (Aviation Maintenance Technician Handbook - Airframe) (), p. 68
[^R0213]: Metal Bending 101: A Guide To Precision Sheet Bending (), p. 12
[^R0426]: Forming of Titanium and Titanium Alloys (2006), p. 13
