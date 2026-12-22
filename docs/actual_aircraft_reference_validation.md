# Actual Aircraft Reference Validation

## Status

Public reference comparison completed for the E195-E2. Physical validation of the project aircraft remains pending. The project is a conceptual design and has not been shown to match the reference aircraft.

## Reference comparison

| Quantity | Project assumption | E195-E2 reference | Finding |
|---|---:|---:|---|
| Conceptual mass | 60,000 kg | 61,500 kg standard maximum take-off weight | Below the reference limit; actual mass closure is unverified |
| Wingspan | 28 m | 35.12 m | Different geometry |
| Wing area | 92 m² | 103 m² | Different geometry |

EASA identifies the reference model as ERJ 190-400. Its type certificate data sheet lists 61,500 kg and 62,500 kg maximum take-off weight options associated with service bulletins 190E2-00-0042 and 190E2-00-0058 respectively. The applicable limit depends on configuration. These limits do not establish the project aircraft's actual mass.

## Outstanding evidence

- Configuration-specific weight and balance statement and mission mass breakdown.
- Structural drawings, material specifications and design allowables.
- Substantiated critical load cases and load distribution.
- Correlated structural analysis and relevant physical test evidence reviewed by qualified engineers.

The simplified spar geometry, material properties and equal load sharing remain assumptions. Numerical agreement within the model does not establish physical validation or airworthiness.

## Sources

- [EASA type certificate data sheet IM.A.071, issue 27, section 5](https://www.easa.europa.eu/en/downloads/7382/en#page=41)
- [Embraer E-Jets E2 Airport Planning Manual, section 2.2](https://www.embraer.com/media/vmsjxvk5/e-jets-e2_apm_e-jetse2.pdf#page=18)
- [Project validation gap assessment](validation_gap_assessment.md)

## ICAF 2021 fatigue evidence

The [ICAF Brazil review](https://www.icaf.aero/ajax/showPDF.php?filename=ICAF+2021+National+Review+-+Brazil.pdf&pad=docs%2FNational_reviews%2F&year=2021) describes an E195-E2 full-scale fatigue test and a separate E190-E2 wing fatigue test. It notes differences between the wings. See section 7 and figures 7-3 and 7-6.

This is evidence of a reference test programme. It provides no correlation for the project's 28 m wing or its assumed spar geometry and material. Project-specific physical structural validation remains open.

The [Embraer E195-E2 specification](https://embraer.com/media/ue1bdfnq/e195-e2-spec-1.pdf) lists a 62,500 kg maximum takeoff weight. The applicable limit depends on configuration. The project's assumed 60,000 kg mass still needs a configuration-specific weight-and-balance statement.

## Evidence review — 22 December 2026

| Area | Public reference evidence | Project validation status |
|---|---|---|
| Aircraft mass | Embraer planning limits and the EASA type certificate describe reference configurations. | Actual operating mass, component weights, centre of gravity and mission mass remain unverified. |
| Spar material and dimensions | Figeac announced titanium spars for E190-E2/E195-E2 and described a large dimension exceeding 3 m. | Exact alloy, product specification, design allowables and complete dimensions remain unverified. The model uses assumed aluminium and solid rectangular geometry. |
| Buckling and torsion | The current model contains bending calculations. | No substantiated buckling or torsion margins. Structural layout, loads, restraints and correlated analysis are needed. |
| Fatigue | ICAF 2021 reports an E195-E2 full-scale fatigue test programme and a separate E190-E2 wing fatigue test. | No project-specific fatigue spectrum, damage-tolerance substantiation or correlated life prediction. |
| Physical testing | ICAF describes the reference test programme. | No project-specific physical test results or validated correlation were supplied. |

The saved-result numerical test suite passed all six checks on 22 December 2026. These checks verify arithmetic under the model assumptions. They do not establish aircraft airworthiness or physical validation.

### Sources

- [Embraer E-Jets E2 Airport Planning Manual](https://www.embraer.com/media/vmsjxvk5/e-jets-e2_apm_e-jetse2.pdf)
- [EASA ERJ 190 type certificate data sheet index](https://www.easa.europa.eu/en/document-library/type-certificates/aircraft-cs-25-cs-22-cs-23-cs-vla-cs-lsa/easaima071-embraer-erj-190)
- [Figeac Aéro public filing](https://echanges.dila.gouv.fr/OPENDATA/AMF/ACT/2015/10/FCACT032168_20151012.pdf)
- [Figeac Aéro presentation, slide 31](https://www.figeac-aero.com/sites/default/files/160106_figeac_presentation-resultats-semestriels-2015-2016-vdef.pdf#page=31)
- [ICAF 2021 Brazil review, section 7](https://www.icaf.aero/ajax/showPDF.php?filename=ICAF+2021+National+Review+-+Brazil.pdf&pad=docs%2FNational_reviews%2F&year=2021)
