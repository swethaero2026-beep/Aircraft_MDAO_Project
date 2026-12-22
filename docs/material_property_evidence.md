# Material Property Evidence

## Project assumptions

The structural model uses an unspecified aluminium alloy with yield strength 324 MPa, Young's modulus 70 GPa and density 2,700 kg/m^3. No alloy, temper, product form or material allowable is specified in the model.

## Published comparison

The [ASM Material Data Sheet for 2024-T4 / 2024-T351](https://asm.matweb.com/search/specificmaterial.asp?bassnum=ma2024t4) lists 324 MPa as a typical tensile yield strength. The [Gabrian 2024 alloy data sheet](https://www.gabrian.com/wp-content/uploads/2018/10/2024-Aluminum-Alloy-Properties.pdf) lists 324 MPa yield strength, 73.1 GPa modulus and 2,780 kg/m^3 density for its 2024-T4/T351 column.

| Property | Model assumption | Published comparison |
|---|---:|---:|
| Yield strength | 324 MPa | 324 MPa |
| Young's modulus | 70 GPa | 73.1 GPa |
| Density | 2,700 kg/m^3 | 2,780 kg/m^3 |

The comparison gives context for the assumed yield strength. It does not identify the model material or establish a design allowable. Properties depend on temper, product form, thickness, direction and temperature. The model modulus and density differ from the comparison values.

## Status

The assumed yield strength has a published typical comparison. Material selection and application-specific allowables remain unverified. Keep the existing inputs unchanged until an appropriate material specification and supporting data are established.

## Manufacturer comparison

[Kaiser Aluminum sheet and plate data, Table 7.2](https://online.kaiseraluminum.com/depot/PublicProductInformation/Document/1010/Kaiser_Aluminum_Sheet___Plate.pdf#page=15) lists minimum tensile yield values for 2024-T351 plate by specified thickness. For 0.250–0.499 in plate, the listed minimum is 42 ksi (approximately 289.6 MPa). For 3.001–4.000 in plate, it is 41 ksi (approximately 282.7 MPa). Consult the table footnotes and applicable product specification before using these values.

The model's assumed 324 MPa exceeds both listed minima. The earlier typical-value comparison does not establish a design allowable. 2024-T351 is a comparison candidate only. The model remains at 70 GPa, 324 MPa and 2,700 kg/m^3. An actual material selection requires product form, thickness, direction, environment and applicable design allowables.
