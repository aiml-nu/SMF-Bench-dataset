---
type: Property
title: cutting speed
description: Cutting speed is the peripheral surface speed at the cutter or workpiece circumference, converted to spindle RPM based on diameter.
tags:
- machining
- cutting speed
- spindle speed
- drilling
- turning
- feed
sources:
- id: R0328
  resource: /references/R0328.md
  title: 'TO 34-1-10 Technical Manual: Machining Equipment and Fundamentals'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Cutting speed is the feet of workpiece surface, measured at the circumference, that passes the cutter per minute, expressed in feet per minute (FPM) or surface feet per minute (SFPM) [^R0328]. It differs from spindle speed, which is given in RPM, so it must be converted to spindle RPM using the diameter [^R0328]. Peripheral speed allows cutting speeds to be compared across different operations [^R0328].

# Key facts

### Definition and speed relationship
- Peripheral speed is measured in surface feet per minute (SFPM) and allows comparing cutting speeds across operations [^R0328].
- Cutting speed is the feet of workpiece surface at the circumference passing the cutter bit per minute (FPM) and differs from spindle speed in RPM [^R0328].
- To keep cutting speed uniform, spindle speed must be higher for small-diameter workpieces and lower for large-diameter workpieces [^R0328].

### Tool material and drills
- Carbon steel twist drills run at rotational speeds 40 to 50 percent higher than HSS drills at about the same feed [^R0328].
- Cutting speed should be reduced by 20-50 percent when high-speed steel bits are used [^R0328].

### Typical values (carbide inserts, straight turning)
- Recommended cutting speeds range from about 50-100 FPM for stainless steel and tool steel to 200-400 FPM for aluminum [^R0328].
- Threading speeds are roughly half of turning speeds [^R0328].

### Effects of feed, depth and vibration
- Cutting speed should be reduced when feed or depth of cut is increased, to avoid overheating and excessive tool wear [^R0328].
- Excessive vibration on long, small-diameter workpieces or poorly maintained lathes can be reduced by lowering cutting speed to achieve a smooth finish [^R0328].

# Equations
- $RPM = \frac{SFPM \times 12}{\pi \times D}$, where $RPM$ is spindle speed, $SFPM$ is peripheral speed in feet per minute, $12$ converts feet to inches, and $D$ is drill diameter in inches [^R0328]. The source notes the 12 factor is implied by the worked example, and the same form is given with FPM [^R0328].
- $RPM = \frac{12 \cdot FPM}{\pi \cdot D}$, where $FPM$ is cutting speed in feet per minute and $D$ is workpiece diameter in inches; $\pi \approx 3.1416$ [^R0328].

# Practical guidance
- Convert cutting speed to spindle RPM using the diameter; use higher RPM for small diameters and lower RPM for large diameters [^R0328].
- Reduce cutting speed when using high-speed steel bits (by 20-50 percent) and when feed or depth of cut is increased [^R0328].
- Lower cutting speed to reduce vibration on long, small-diameter workpieces or poorly maintained lathes and achieve a smooth finish [^R0328].
- Use about half the turning speed for threading [^R0328].

# Related concepts

- [twist drill](/tooling_equipment/twist-drill.md)
- [feed per revolution](/process_design_simulation/feed-per-revolution.md)
- [high-speed steel](/tooling_equipment/high-speed-steel.md)
- [spindle speed](/rate_temperature/spindle-speed.md)
- [feed](/rate_temperature/feed.md)
- [depth of cut](/rate_temperature/depth-of-cut.md)
- [cutting oil](/tribology/cutting-oil.md)

[^R0328]: TO 34-1-10 Technical Manual: Machining Equipment and Fundamentals (2025), p. 55, 57, 118, 119
