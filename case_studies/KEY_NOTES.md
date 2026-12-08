# Notes on the frozen case-study keys (2026-12-08)

These notes correct explanations and citations inside the key files. They change no key value, range,
critical rule or key point, so no score changes. The frozen key files are left untouched so that their
hashes stay valid; read them together with this file.

Source: adversarial review of 2026-12-08 (independent re-derivation of all ten keys plus a sceptic check).
All key values were confirmed by an independent solution.

## Explanation and citation corrections (no effect on scores)

1. **E_rollform, Halmos Eq 5.19 (basis and worked solution of `forming_passes`).**
   The basis uses alpha = 180 deg (both bends). In the source, alpha is the total formed angle on the
   larger side of the guide plane, which is 90 deg for the symmetric U-channel. Correct working:
   bracket 6.286 + 0.457 + 1 = 7.74, n = 7.74 x 1.1165 = 8.6 passes, or about 9.1-10.1 with s = 1-1.05
   and f = 0.5-1.0. The key (10 passes) and the accepted range (4-16) stay valid.

2. **F_flowform, `why_this_range` of `passes` and the key_log note.**
   The text says centre-burst cracking occurs at "about 18 % and below" per pass. The source
   (SP008-c00006) says centre burst occurs when the per-pass thinning is "small (usually 20%~30% or
   less)"; 18 % is one example in a figure caption (Fig. 3). The accepted range (2-8 passes) was set
   from the writer's and the blind checker's sourced practice ranges.

3. **D_can, ironing cap per pass (key.py comment "R0415").**
   R0415 p7 concerns nickel alloys (wall thinning during a draw), not a limit per ironing ring.
   The applicable source is R0565 p11 (three ironing dies, wall reduced to about a third) and
   R0565 Eq 8.22 (theoretical maximum of about 50 % per die).

4. **I_airbend, key_log note on `min_flange` ("rules 4t+r and 4(t+r) give up to 47 mm").**
   This holds for bend radii up to 6.75 mm (V <= 40 mm). With V = 50 mm and the chart radius of 8 mm,
   4(t+r) gives 52 mm. No answer was affected (observed failures: 15, 50 and 150 mm).

## Known scoring limitations (left as frozen; documented for transparency)

5. **Press check, cases A-C (`P >= F + BHF`), exact comparison.** One answer in the paper's conditions
   fails only through floating-point rounding: qwen3.6-27b, crgap, A_steel|2 (253.1 vs
   107.3 + 145.8 = 253.10000000000002). Effect: +0.19 points on that model's crgap mean if counted
   as passed; no other result changes.
6. **C_stainless punch radius lower bound** is computed as 2.4000000000000004 mm; no answer gave
   exactly 2.4 mm, so no result is affected.
7. **Judgement choices reviewed but kept:** aluminium first-draw cap 1.81 (R0402 p109, LDR 1.8);
   flow forming 9 or more passes counted as critical; hydroforming has no critical lower limit on the
   calibration pressure; stretch-forming jaw check uses factor 1.0 (as stated in the task rule).
