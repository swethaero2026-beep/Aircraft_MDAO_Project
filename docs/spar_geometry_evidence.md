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

## Geometry review

The model uses a 14 m semi-span and two identical, linearly tapered solid rectangles per wing. The root area is 0.0855 m^2 and the tip area is 0.0240 m^2 per spar. Integrating the area gives 0.7224 m^3 per spar and 2.8896 m^3 for four spars. At the assumed density this gives 7,801.92 kg for both wings.

The [FAA airframe handbook](https://www.faa.gov/regulations_policies/handbooks_manuals/aviation/FAA-H-8083-31B_Aviation_Maintenance_Technician_Handbook.pdf#page=39) describes cap-and-web and built-up spar arrangements. The solid rectangles are a simplified model. Actual spar locations, cap and web dimensions, wing-box boundaries, connections and load sharing have not been established from aircraft drawings.

Geometry arithmetic is checked for the stated assumptions. Physical geometry validation remains open until configuration-specific drawings and structural evidence are available. No model dimensions were changed.

## E195-E2 dimensional comparison

The [Embraer E-Jets E2 Airport Planning Manual, section 2.2](https://www.embraer.com/media/vmsjxvk5/e-jets-e2_apm_e-jetse2.pdf#page=18) lists a 35.12 m span for the E195-E2 and 103 m^2 reference wing area for the E190-E2 and E195-E2. The project uses 28 m and 92 m^2, respectively. These public external dimensions do not establish internal spar dimensions.

The project span is approximately 20.3% smaller and its area approximately 10.7% smaller than the reference. The assumed solid rectangular spar geometry cannot be attributed to the E195-E2. No configuration-specific spar drawing was identified in this review.

## Figeac E2 spar size evidence

[Figeac Aéro's 2015/16 results presentation, slide 31](https://www.figeac-aero.com/sites/default/files/160106_figeac_presentation-resultats-semestriels-2015-2016-vdef.pdf#page=31) associates E190-E2 and E195-E2 with titanium spars described as having a large dimension exceeding 3 m. This is a reported size threshold. The presentation does not provide a complete drawing, exact length, cross-section, taper or spar location.

The model's 14 m solid rectangular spar with its assumed root and tip dimensions cannot be verified against that threshold. Its volume and mass remain conceptual estimates. Configuration-specific drawings are still required to validate actual geometry.
