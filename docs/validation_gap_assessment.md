# Aircraft Validation Gap Assessment

## Scope

This assessment compares the conceptual model with available reference data and identifies evidence needed for physical validation. It does not establish airworthiness or structural compliance.

## Aircraft mass

The project uses 60,000 kg as an assumed conceptual mass. The [Embraer Airport Planning Manual](https://www.embraer.com/media/vmsjxvk5/e-jets-e2_apm_e-jetse2.pdf#page=17) lists 61,500 kg MTOW, 51,850 kg MZFW and 13,690 kg maximum usable fuel for its standard E195-E2 configuration. Embraer also announced a [62,500 kg MTOW upgrade](https://www.embraer.com/media-center/en?detail=13439&mediatype=NEWS). Limits depend on the applicable configuration.

The 60,000 kg input is below the cited standard MTOW. Actual mass closure remains unverified. The provisional 35,750 kg operating mass and illustrative payload/fuel scenarios in project_mass_ledger.md are assumptions. A configuration-specific operating mass statement and mission mass breakdown are missing.

## Geometry and material

| Quantity | Project | Embraer reference |
|---|---:|---:|
| Wingspan | 28 m | 35.12 m |
| Reference wing area | 92 m^2 | 103 m^2 |

Source: [Embraer Airport Planning Manual, section 2.2](https://www.embraer.com/media/vmsjxvk5/e-jets-e2_apm_e-jetse2.pdf#page=18). The project geometry is approximately 20.3% shorter in span and 10.7% smaller in area than the cited reference. The project is a distinct concept and its structural results cannot be assigned to the E195-E2.

The solid rectangular spar dimensions, equal load sharing and 70 GPa / 324 MPa / 2,700 kg/m^3 material properties are assumptions. See spar_geometry_evidence.md and material_property_evidence.md. Published typical yield data provide context but do not establish the actual material or design allowables.

## Structural validation

| Check | Status | Evidence gap |
|---|---|---|
| Bending arithmetic | Checked | Independent calculation agrees for the assumed model |
| Tip deflection arithmetic | Checked | Independent bending-only calculation agrees |
| Internal load distribution | Unverified | Equal spar sharing is assumed |
| Strength and deformation | Partial | No substantiated critical load cases or allowable deflection |
| Buckling, torsion, joints | Not assessed | Detailed structure and separate analysis needed |
| Fatigue and damage tolerance | Not assessed | Load history, details and substantiation needed |
| Physical validation | Not performed | No configuration-specific test or validated structural model supplied |

The load-factor study is illustrative. The yield-to-stress ratio is not evidence of compliance. The [FAA proof-of-structure guidance](https://www.faa.gov/regulations_policies/advisory_circulars/index.cfm/go/document.information/documentID/1025730) explains the role of reliable analysis and testing. [14 CFR 25.305](https://www.law.cornell.edu/cfr/text/14/25.305), [25.307](https://www.law.cornell.edu/cfr/text/14/25.307) and [25.571](https://www.law.cornell.edu/cfr/text/14/25.571) provide examples of transport-category structural requirements. The applicable certification basis has not been established for this concept.

## Remaining evidence

Obtain a consistent aircraft configuration and mass statement, structural drawings and material allowables, defined critical load cases and a substantiation plan with qualified engineering review. Detailed structural validation remains open. Keep the model inputs unchanged until the intended configuration and evidence basis are decided.
