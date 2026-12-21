# Bending Calculation Evidence

## Scope

Independent arithmetic check of the simplified model in src/structural_analysis.py against results/structural_analysis_results.csv. This does not validate the assumed aircraft geometry, loading or material properties.

## Inputs and assumptions

- Total lift: 588,600.0000004 N
- Semi-span: 14 m
- Lift per wing: 294,300.0000002 N
- Elliptical spanwise lift distribution
- Two identical spars sharing the bending moment equally
- Solid rectangular root section of each spar: 0.15 m wide by 0.57 m high
- Assumed yield strength: 324 MPa

## Independent root moment

For the model's elliptical load, with semi-span a and lift per wing Lw,

q(y) = 4 Lw / (pi a) * sqrt(1 - (y/a)^2)

The root moment is the integral of y q(y) from 0 to a. Evaluating it gives

M_root = 4 Lw a / (3 pi)

This gives approximately 1,748,667.19 N m per wing. The saved numerical result is 1,748,617.99 N m, about 49.20 N m lower (0.002814%). The model uses trapezoidal integration on 1,001 stations.

## Independent root stress

For a rectangular section, the elastic section modulus is Z = b h^2 / 6. The maximum bending stress magnitude is M / Z. See the [University of Illinois bending notes](https://mechref.engr.illinois.edu/sol/bending.html).

For one spar, Z = 0.0081225 m^3 and M = M_root / 2.

| Quantity | Analytical check | Saved model result |
|---|---:|---:|
| Root moment per wing (N m) | 1,748,667.19 | 1,748,617.99 |
| Root bending stress (MPa) | 107.6434 | 107.6404 |
| Yield-to-stress ratio | 3.00994 | 3.01002 |

The analytical and numerical results agree to about 0.0028% for moment and stress. The model reports maximum stress at the root.

## Limitations

The check supports the arithmetic under the stated assumptions. Equal load sharing, solid spar geometry, the yield strength and the lift distribution remain unvalidated. The yield-to-stress ratio does not establish structural compliance. Buckling, fatigue, torsion, stress concentrations and other load cases require separate assessment.
