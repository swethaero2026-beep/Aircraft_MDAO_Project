# Aircraft MDAO - Engineering Input Data
## 1. Aircraft Configuration
* Aircraft mass: 60000 kg (assumed conceptual design mass)
* Aircraft mass basis: UNVERIFIED
* Aircraft weight: 588600 N
* Wingspan: 28 m
* Wing area: 92 m^2
* Aspect ratio: 8.522
## 2. Flight Conditions
* Cruise velocity: 230 m/s
* Altitude: 10000 m
* Air density: 0.4135 kg/m^3
## 3. Aerodynamic Parameters
* Initial lift coefficient (CL): 0.6
* Zero-lift drag coefficient (CD0): 0.02
* Oswald efficiency factor: 0.8
## 4. Derived Parameters
* Dynamic pressure: 10932.575 Pa
## 5. Optimization Setup
* Design variable: CL
* CL lower bound: 0.5
* CL upper bound: 1.2
* Objective: Minimize drag
* Constraint: Lift >= aircraft weight (mass * gravity)
* Optimizer: SLSQP
## 6. Simplified Structural Estimate
* Wing lift is split equally between the two wings and distributed elliptically across each half-span.
* Each wing uses two solid rectangular spars.
* Spar dimensions: root 0.15 m x 0.57 m; tip 0.08 m x 0.30 m.
* Material assumptions: Young's modulus 70 GPa, yield strength 324 MPa, density 2700 kg/m^3.
* The analysis reports bending stress, factor of safety, stress margin, spar mass, and tip deflection.
## 7. Model Limitations
* Conceptual aerodynamic model.
* Uses a parabolic drag polar.
* No CFD validation.
* Structural estimate is a simplified beam calculation, not a validated wing design.
* Spar dimensions and material properties are assumed, not certified.
* No maneuver/gust load factor, spar self-weight, ribs, skin, torsion, buckling, or allowable-deflection check.
* No propulsion or fuel-consumption model.
* No compressibility correction.
* Aircraft mass basis is unverified; mass closure has not been completed.
* Calculated spar mass is reported separately and is not added to aircraft mass.
