# Aircraft MDAO Viva Notes

## One-minute introduction

My project is a conceptual aircraft multidisciplinary design analysis and optimization study. I used OpenMDAO to minimize calculated drag while maintaining a minimum lift constraint. The optimized lift was about 588,600 N and the calculated drag decreased by about 2.26% from the baseline. I then used a simplified wing-beam model to estimate bending stress, tip deflection and a yield-to-stress ratio. I studied three load factors and displayed the results in a Streamlit dashboard. The numerical checks agree with the model assumptions. The project does not establish the airworthiness of a real aircraft.

## Practice questions and answers

### 1. What is modeling?
Modeling means representing a system with equations and assumptions so we can predict its behaviour. Here, the aerodynamic model predicts lift and drag, and the structural model estimates bending response.

### 2. What does MDAO mean?
Multidisciplinary Design Analysis and Optimization combines analysis from different engineering disciplines with an optimization process. This project connects aerodynamic results to a preliminary structural analysis.

### 3. What was your main objective?
To minimize calculated aerodynamic drag while keeping lift at or above the assumed aircraft weight, then examine the simplified wing response.

### 4. Why did you use OpenMDAO?
OpenMDAO provides a framework for connecting model components, calculating derivatives and running a constrained optimizer.

### 5. What variable did the optimizer change?
It changed the lift coefficient, C_L. The wing area and assumed aircraft mass stayed fixed in this optimization.

### 6. What is the lift equation?
L = ½ ρ V² S C_L. Here ρ is air density, V is speed, S is reference wing area and C_L is the lift coefficient.

### 7. What is the drag equation?
D = ½ ρ V² S C_D. The model uses a simplified parabolic drag polar to estimate C_D.

### 8. What is the drag polar used here?
C_D = C_D0 + C_L² / (π e AR). The parameters e and AR are the Oswald efficiency factor and aspect ratio.

### 9. What is aspect ratio?
For this model, AR = b²/S, where b is wingspan and S is wing reference area. The project values give an aspect ratio of about 8.52.

### 10. What is the optimized result?
The optimized lift is about 588,600 N and drag is about 36,200.42 N. Baseline drag is about 37,037.33 N.

### 11. Did lift-to-drag ratio improve?
It decreased slightly, from about 16.3005 to 16.2595. The baseline and optimized lift values differ, so the drag reduction does not demonstrate an equal-lift efficiency improvement.

### 12. What is the structural model?
It treats each wing as a simplified cantilever beam with two identical solid rectangular spars. It assumes an elliptical lift distribution and equal bending-moment sharing.

### 13. What is bending stress?
It is the normal stress caused by bending. For the assumed elastic section, the maximum magnitude is M/Z, where M is the moment on the spar and Z is its section modulus.

### 14. What is the baseline bending result?
The model gives about 107.64 MPa maximum bending stress at the root and about 0.3754 m tip deflection.

### 15. How did you calculate the factor of safety?
The reported ratio is assumed yield strength divided by calculated bending stress. With 324 MPa and 107.64 MPa, it is about 3.010. This ratio covers the simplified yield check only.

### 16. What happens at load factor 2.0?
The model gives about 215.28 MPa bending stress, 0.7508 m tip deflection and a yield-to-stress ratio of about 1.505. These are illustrative static cases.

### 17. Why does stress increase with load factor?
The study scales the applied lift while keeping geometry and material properties fixed. In this linear model, bending stress scales with the applied load.

### 18. What does the spar mass represent?
The model estimates about 3,900.96 kg for both spars on one wing and 7,801.92 kg for both wings. It uses assumed solid rectangular geometry and density.

### 19. How did you check the calculations?
I compared the root moment, stress, spar mass and deflection with independent calculations. Six automated checks passed for the saved conceptual results, and the model rerun matched the saved CSV values.

### 20. Is the 60,000 kg mass verified?
No. It is an assumed conceptual input. Illustrative payload and fuel scenarios can add up to 60,000 kg, but the actual component mass breakdown remains unverified.

### 21. Is this an E195-E2 structural model?
The E195-E2 is a reference for comparison. The project has a 28 m span and 92 m² area, while the cited reference lists 35.12 m and 103 m². The project represents a separate concept.

### 22. Is equal spar load sharing guaranteed?
No. It is an assumption for identical spars in the simplified model. Real load distribution depends on stiffness, connections, structural layout and loading.

### 23. Have buckling, torsion and fatigue been validated?
The current model does not establish them. They need additional structural details, applicable loads and material evidence. The fatigue example in the notes is an illustrative stress range.

### 24. What is the difference between verification and validation?
Verification checks that the calculations implement the stated model correctly. Validation checks whether the model represents the intended physical system adequately for its use.

### 25. What would you improve next?
I would establish a consistent mass and geometry basis, obtain appropriate material and load data, and then assess the missing structural effects with qualified review.

### 26. What does Streamlit do here?
It displays saved results and interactive plots. During the demonstration I can compare baseline and optimized performance and show the load-factor trends.

## Demo order

1. Open the dashboard using the command in README section 13.
2. Show the baseline and optimized lift and drag values.
3. Show the wing bending plot and the load-factor stress and yield-ratio plots.
4. Explain the assumed material, mass and equal load sharing.
5. Finish with the validation limits.

## Quick practice

Project purpose, equations, results, limitations indha order-la practice pannunga. Values sollumbodhu units mention pannunga. Real aircraft certification complete-nu claim panna vendaam.
