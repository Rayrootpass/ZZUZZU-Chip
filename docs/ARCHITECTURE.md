# Architecture hypothesis — Rev A

```text
Electrical control / calibration ────────────────────────────────┐
Laser(s) → modulation → splitter / WDM → phase-controlled tiles → optical mixing → photodetection → ADC / digital output
                         ↑                       ↓                │
                 routing and loss          optional amplification  │
                 budget constraints        (noise/power tradeoff)  │
Temperature stabilization / packaging ────────────────────────────┘
```

## Important distinctions
- A path is not automatically an independent multiply-accumulate operation. Define useful work and count it separately.
- Optical interference can implement linear transforms, but nonlinearities, data movement, memory, and readout may require electronics.
- Amplification restores optical power but introduces noise and consumes energy.
- Vacuum is optional: it can reduce gas-related loss for free-space optics, but does not eliminate mirror, waveguide, coupling, or detector losses. A vacuum chamber may be unnecessary for telecom-wavelength integrated photonics.
- Thermal regulation stabilizes phase; refrigeration is not inherently required.
- A 50 × 50 × 5 mm envelope is an **unvalidated placeholder**, not a package specification.

## Baseline mathematical model
For total optical input power P, N equally illuminated paths, S stages with insertion loss L dB per stage:

`P_path = P × 10^(-S × L / 10) / N`

This ignores nonuniformity, phase noise, shot noise, crosstalk, routing constraints, optical fan-out, detector bandwidth, calibration, and electrical overhead.

## Candidate experiments
1. Validate insertion loss and power distribution in a 16-path model.
2. Add realistic detector noise and target bit-error / numerical error metrics.
3. Implement a small optical matrix transform model and compare with CPU numerical ground truth.
4. Analyze total wall-plug energy including lasers, drivers, detectors, ADCs, cooling, and calibration.
5. Only then consider hardware architecture and a manufacturable PIC design.
