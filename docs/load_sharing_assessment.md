# Load-Sharing Sensitivity Assessment

## Scope

The conceptual model assumes two identical spars carry equal shares of the wing bending moment. The actual load paths have not been established. This arithmetic sensitivity study explores hypothetical unequal moment shares while holding the saved root moment and each spar's root section modulus fixed.

## Method

The saved baseline stress at a 50% moment share is 107.64038 MPa. For a hypothetical larger share f, the corresponding stress is 107.64038 × f / 0.5 MPa. The yield-to-stress ratio uses the model's assumed 324 MPa yield strength.

| Moment split | Higher root stress at n = 1 | Yield-to-stress ratio at n = 1 |
|---|---:|---:|
| 50% / 50% | 107.64 MPa | 3.010 |
| 55% / 45% | 118.40 MPa | 2.736 |
| 60% / 40% | 129.17 MPa | 2.508 |

At n = 2, the hypothetical 60% share gives 258.34 MPa and a yield-to-stress ratio of about 1.254. The load factors and split fractions are illustrative.

## Interpretation

The sensitivity shows how the assumed moment allocation affects the reported stress for fixed section geometry. The unequal splits are not predictions of the current identical-spar model. Real load sharing depends on the structure, stiffness, connections and loading. The calculation does not establish that these splits are physically compatible or conservative.

## Evidence needed

A configuration-specific structural layout, stiffness and connection information, substantiated loads, and validated analysis or relevant test evidence are needed to establish internal load distribution. The [FAA proof-of-structure guidance](https://www.faa.gov/regulations_policies/advisory_circulars/index.cfm/go/document.information/documentID/1025730) discusses substantiation through reliable analysis and testing.

Status remains unverified for actual load sharing. No project model inputs were changed.
