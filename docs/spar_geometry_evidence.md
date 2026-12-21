# Spar Geometry Evidence

## Model assumptions

The model uses two identical solid rectangular spars per wing, with linearly tapered width and height over a 14 m semi-span.

| Dimension | Root | Tip |
|---|---:|---:|
| Width | 0.15 m | 0.08 m |
| Height | 0.57 m | 0.30 m |

These values are assumptions in src/structural_analysis.py. No E195-E2 structural drawing or configuration-specific source has been established for them.

## Reference context

The [FAA Aviation Maintenance Technician Handbook, Airframe](https://www.faa.gov/regulations_policies/handbooks_manuals/aviation/FAA-H-8083-31B_Aviation_Maintenance_Technician_Handbook.pdf#page=38) describes box-beam wing construction in air transport aircraft. The handbook also describes spar caps and webs. This supports the need to distinguish real structural construction from the solid rectangular idealization. It does not verify the project's dimensions or load sharing.

## Independent volume and mass check

For linear taper, let t run from 0 at the root to 1 at the tip. The cross-sectional area is A(t) = (0.15 - 0.07t)(0.57 - 0.27t) m^2.

Integrating over the 14 m semi-span gives 0.7224 m^3 per solid spar. Four spars give 2.8896 m^3. At the assumed density of 2,700 kg/m^3 this gives 7,801.92 kg, consistent with the saved model result.

## Status

The volume arithmetic is consistent with the assumed solid geometry. The actual spar configuration, dimensions, material and mass remain unverified. This estimate excludes other wing components and is not a measured E195-E2 spar mass. A configuration-specific structural source would be required for physical validation.
