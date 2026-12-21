# Validation Closure Register

## Conditional mass check

Assume 60,000 kg is takeoff mass and 35,750 kg is operating mass excluding payload and usable fuel. The E195-E2 standard limits are reference comparisons only.

- Payload plus usable fuel equals 24,250 kg.
- Reference MZFW of 51,850 kg implies a maximum payload of 16,100 kg.
- Reference usable fuel capacity of 13,690 kg implies a minimum payload of 10,560 kg.
- Conditional fuel range is 8,150 to 13,690 kg.
- Takeoff mass is 1,500 kg below the reference MTOW of 61,500 kg.
- The model estimates 3,900.96 kg for two spars on one wing and 7,801.92 kg across both wings. If included in operating mass, the unallocated remainder is 27,948.08 kg. Avoid double counting.

These bounds do not establish actual mass, balance or mission feasibility.

## Evidence needed for closure

| Area | Current status | Evidence needed |
|---|---|---|
| Mass and balance | Conditional arithmetic checked | Configuration-specific weight and balance, component breakdown, payload and mission fuel |
| Geometry and material | Assumptions documented | Structural drawings, material specification and design allowables |
| Loads and load sharing | Illustrative calculations checked | Substantiated loads, structural layout and validated load distribution |
| Strength and deformation | Numerical checks passed | Applicable limits and correlated analysis or relevant test evidence |
| Buckling and torsion | Open | Panel and joint details, restraints, torque and load paths |
| Fatigue and damage tolerance | Screening only | Representative load spectrum, detail-specific data and substantiation |
| Physical validation | Open | Relevant test evidence or validated analysis reviewed by qualified engineers |

## Project references

- docs/project_mass_ledger.md
- docs/actual_aircraft_reference_validation.md
- docs/structural_validation_assessment.md
- docs/load_sharing_assessment.md
- docs/buckling_torsion_fatigue_assessment.md
