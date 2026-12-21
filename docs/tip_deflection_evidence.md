# Tip Deflection Calculation Evidence

## Scope

This is an independent numerical check of the Euler-Bernoulli bending-only deflection in src/structural_analysis.py. It checks the stated idealization and does not validate the physical wing.

## Inputs

- Semi-span a = 14 m
- Lift per wing Lw = 294,300.0000002 N
- Young's modulus E = 70 GPa
- Two identical solid rectangular spars per wing
- Width b(u) = 0.15 - 0.07u m
- Height h(u) = 0.57 - 0.27u m
- u = y/a, with y measured from the fixed root
- Elliptical lift distribution and zero root displacement and rotation

## Independent method

The unit-load method gives the bending displacement at the tip as the integral from 0 to a of M(y)(a-y)/(E I_total(y)) dy. Here M(y) is the wing bending moment and I_total(y) = 2 b(y) h(y)^3 / 12.

For the assumed elliptical load, let r = sqrt(1-u^2). Then

M(y) = (4 Lw a / pi) [r^3/3 - u (pi/4 - (u r + asin(u))/2)]

Using this expression and composite Simpson integration gives 0.37544334 m. Results at 1,000 and 10,000 intervals agree to the displayed precision.

The saved model result is 0.37542433 m. The difference is approximately 0.00001901 m (0.0190 mm), or 0.00506% of the independent result. Reproducing the model's 1,001-station trapezoidal procedure gives 0.37542433 m.

## Limitations

The agreement supports the arithmetic for the assumed bending model. The geometry, material properties, load sharing and applied loading remain unvalidated. Shear deformation, torsion and aeroelastic effects are excluded. No allowable deflection or structural compliance has been established.

## Method reference

[Engineering LibreTexts, Virtual Work Method](https://eng.libretexts.org/Bookshelves/Mechanical_Engineering/Introduction_to_Aerospace_Structures_and_Materials_%28Alderliesten%29/03%253A_Analysis_of_Statically_Indeterminate_Structures/08%253A_Deflections_of_Structures-_Work-Energy_Methods/8.01%253A_Virtual_Work_Method)
