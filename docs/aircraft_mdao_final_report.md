# Conceptual Aircraft Multidisciplinary Design Analysis and Optimization (MDAO)

**Project Technical Report**

**Author:** Swetha M  
**Discipline:** B.E. Aeronautical Engineering  
**Project Domain:** Aircraft Design and Performance Optimization  
**Software:** Python, OpenMDAO, NumPy, SciPy, Pandas, Matplotlib and Streamlit

---

## Abstract

This project presents a conceptual aircraft design analysis and optimization study using a Python-based computational framework. The primary objective is to evaluate aircraft aerodynamic performance and conduct a preliminary wing structural assessment.

OpenMDAO is used to formulate and solve an aerodynamic drag minimization problem by varying the aircraft lift coefficient while satisfying a minimum lift constraint. A separate structural analysis module evaluates wing loading, bending moment, bending stress, tip deflection and factor of safety.

A load-factor sensitivity study is also performed to investigate the effect of increasing structural loads on wing performance. Results are stored in CSV files and visualized through plots and a Streamlit dashboard.

The optimized aerodynamic model predicts a drag reduction of approximately 2.26% compared with the baseline configuration. The structural analysis identifies the limitations of the preliminary spar design, particularly at higher load factors.

This project demonstrates a computational workflow for preliminary aircraft performance analysis. It is a conceptual study and does not represent a certified or flight-ready aircraft design.

## 1. Project Objectives

1. Develop a Python-based conceptual aircraft analysis framework.
2. Model aircraft aerodynamic performance using lift and drag equations.
3. Apply OpenMDAO for constrained aerodynamic optimization.
4. Check numerical derivative consistency using finite-difference calculations.
5. Perform preliminary wing structural analysis.
6. Study the effect of different load factors on structural performance.
7. Generate engineering plots and CSV result files.
8. Develop an interactive dashboard for performance visualization.
## 2. Aircraft Configuration and Design Inputs

The project uses a conceptual aircraft configuration with the following preliminary design parameters.

| Parameter | Value |
|---|---:|
| Aircraft type | Conceptual aircraft |
| Wingspan | 28.0 m |
| Wing reference area | 92.0 m² |
| Aircraft mass | 60,000 kg |
| Cruise velocity | 230.0 m/s |
| Air density | 0.4135 kg/m³ |
| Initial lift coefficient (CL) | 0.600 |
| Zero-lift drag coefficient (CD0) | 0.020 |
| Oswald efficiency factor | 0.800 |

### 2.1 Design Assumptions

- The aircraft is treated as a conceptual fixed-wing configuration.
- The aerodynamic model uses a simplified drag polar.
- The reference wing area and aircraft mass remain constant during aerodynamic optimization.
- The structural model uses a simplified wing and spar representation.
- The analysis assumes symmetric lift distribution between the two wings.

### 2.2 Design Limitations

These inputs are preliminary assumptions for computational analysis. They are not derived from a complete aircraft specification or validated flight-test data.

The model does not include a complete aircraft geometry, detailed airfoil characteristics, propulsion integration, aeroelastic effects or a validated certification load envelope.
## 3. Aerodynamic Mathematical Model

The aerodynamic analysis uses the steady-level-flight lift equation and a simplified parabolic drag polar.

### 3.1 Lift Equation

The aircraft lift is calculated using:

\[
L = \frac{1}{2}\rho V^2 S C_L
\]

Where:

- \(L\) = Lift force (N)
- \(\rho\) = Air density (kg/m³)
- \(V\) = Flight velocity (m/s)
- \(S\) = Wing reference area (m²)
- \(C_L\) = Lift coefficient

### 3.2 Drag Equation

The drag force is calculated using:

\[
D = \frac{1}{2}\rho V^2 S C_D
\]

The simplified drag polar is:

\[
C_D = C_{D0} + \frac{C_L^2}{\pi e AR}
\]

Where:

- \(C_D\) = Total drag coefficient
- \(C_{D0}\) = Zero-lift drag coefficient
- \(e\) = Oswald efficiency factor
- \(AR\) = Wing aspect ratio

The aspect ratio is:

\[
AR = \frac{b^2}{S}
\]

Where \(b\) is the wingspan.

### 3.3 Aerodynamic Optimization

OpenMDAO is used to formulate a constrained optimization problem.

**Objective:**

Minimize aerodynamic drag:

\[
\min D(C_L)
\]

**Design variable:**

\[
0.5 \leq C_L \leq 1.2
\]

Initial design variable:

\[
C_{L,initial}=0.6
\]

**Constraint:**

\[
L \geq 588600\ N
\]

The lift constraint represents the aircraft weight used in this conceptual model:

\[
W=mg=60000 \times 9.81=588600\ N
\]

### 3.4 Optimization Algorithm

The SLSQP (Sequential Least Squares Programming) optimizer is used to solve the constrained optimization problem.

The optimizer adjusts the lift coefficient to minimize drag while satisfying the minimum lift requirement.

### 3.5 Derivative Verification

The aerodynamic model's total derivatives with respect to the lift coefficient were checked using OpenMDAO's derivative-checking functionality. The component partial derivatives are approximated numerically using finite differences (`method='fd'`). Therefore, this is a numerical consistency check, not a verification of independently implemented analytical derivatives. The reported relative errors indicate close agreement between the numerical derivative calculations used in the check.

The integrated analysis produced the following relative errors:

| Quantity | Relative error |
|---|---:|
| Drag derivative | \(1.114738 \times 10^{-10}\) |
| Lift derivative | \(3.798555 \times 10^{-12}\) |

These very small relative errors indicate numerical consistency between the derivative calculations used in the OpenMDAO check for the implemented model.
## 4. Aerodynamic Optimization Results

The aerodynamic optimization was performed using OpenMDAO and the SLSQP optimization algorithm.

The baseline configuration was evaluated first, followed by the optimized configuration.

### 4.1 Baseline and Optimized Results

| Parameter | Baseline | Optimized |
|---|---:|---:|
| Lift coefficient (CL) | 0.600 | 0.585 |
| Lift (N) | 603,726.54 | 588,600.00 |
| Drag coefficient (CD) | 0.03681 | 0.03598 |
| Drag (N) | 37,037.33 | 36,200.42 |
| Lift-to-drag ratio (L/D) | 16.3005 | 16.2595 |

### 4.2 Drag Reduction

The drag reduction is calculated as:

\[
\Delta D = D_{baseline}-D_{optimized}
\]

\[
\Delta D=37037.33-36200.42
\]

\[
\Delta D=836.91\ N
\]

Percentage drag reduction:

\[
\text{Drag Reduction}=
\frac{D_{baseline}-D_{optimized}}{D_{baseline}}\times100
\]

\[
\text{Drag Reduction}\approx2.26\%
\]

### 4.3 Performance Interpretation

The optimized configuration satisfies the minimum lift constraint and produces approximately 2.26% lower drag than the baseline configuration.

However, the lift-to-drag ratio decreases slightly from approximately 16.3005 to 16.2595, a reduction of about 0.25%.

Therefore, the optimization improves the selected objective (drag), but does not improve every aerodynamic performance metric.

### 4.4 Result Files

The aerodynamic results are stored in:

- `results/aircraft_mdao_results.csv`
- `results/aircraft_comparison.csv`

The performance comparison is also visualized in:

- `plots/performance_comparison.png`

## 5. Preliminary Wing Structural Analysis

A preliminary structural analysis was performed to evaluate the wing spar under the calculated aerodynamic loading.

The structural model uses a simplified spar representation and a spanwise lift distribution.

### 5.1 Structural Analysis Parameters

| Parameter | Value |
|---|---:|
| Wingspan | 28.0 m |
| Lift per wing | 294,300 N |
| Root spar width | 0.15 m |
| Root spar height | 0.57 m |
| Tip spar width | 0.08 m |
| Tip spar height | 0.30 m |
| Young's modulus | 70 GPa |
| Material density | 2700 kg/m³ |
| Assumed yield strength | 324 MPa |

The material properties are assumed preliminary values for this conceptual analysis.

### 5.2 Structural Equations

**Second moment of area:**

\[
I=\frac{bh^3}{12}
\]

**Section modulus:**

\[
Z=\frac{I}{c}
\]

Where \(c\) is the distance from the neutral axis to the outermost fibre.

**Bending stress:**

\[
\sigma=\frac{M}{Z}
\]

Where \(M\) is the bending moment.

**Factor of Safety:**

\[
FOS=\frac{\sigma_y}{\sigma}
\]

Where \(\sigma_y\) is the assumed material yield strength.

**Stress margin:**

\[
\text{Stress Margin}=\sigma_y-\sigma
\]

### 5.3 Structural Analysis Results

| Parameter | Calculated value |
|---|---:|
| Root bending moment | 1,748,617.99 N·m |
| Bending stress | 107.64 MPa |
| Factor of Safety | 3.010 |
| Stress margin | 216.36 MPa |
| Tip deflection | 0.375 m |
| Estimated spar mass per wing | 3900.96 kg |
| Estimated total spar mass, both wings | 7801.92 kg |

### 5.4 Structural Interpretation

For the analysed baseline load case, the calculated bending stress is below the assumed yield strength, giving a preliminary factor of safety of approximately 3.010 under the model's equal-load-sharing assumption for two spars.

However, the predicted tip deflection is approximately 0.375 m. This requires further investigation against suitable structural stiffness and aeroelastic requirements.

The estimated spar mass is based on the simplified structural geometry and assumed material density. It does not represent a detailed wing structural mass estimate.

## 6. Load Factor Sensitivity Study

A load factor sensitivity study was performed to investigate how increasing aerodynamic loading affects the preliminary wing structural response.

Three load factor cases were analysed: 1.0, 1.5 and 2.0.

### 6.1 Load Factor Results

| Parameter | n = 1.0 | n = 1.5 | n = 2.0 |
|---|---:|---:|---:|
| Total lift (N) | 588,600 | 882,900 | 1,177,200 |
| Bending stress (MPa) | 107.64 | 161.46 | 215.28 |
| Factor of Safety | 3.010 | 2.007 | 1.505 |
| Tip deflection (m) | 0.375 | 0.563 | 0.751 |
| Spar mass per wing (kg) | 3900.96 | 3900.96 | 3900.96 |

### 6.2 Engineering Interpretation

As the load factor increases, the structural loading and bending stress increase.

The calculated factor of safety decreases as the applied load increases.

- At load factor 1.0, the factor of safety is approximately 3.010 under the equal-load-sharing assumption for two spars.
- At load factor 1.5, the factor of safety is approximately 2.007.
- At load factor 2.0, the factor of safety is approximately 1.505. These values remain preliminary and do not establish structural compliance.
These results are preliminary calculations based on simplified geometry and material assumptions. They do not establish aircraft certification or structural compliance.

### 6.3 Sensitivity Study Plots

The structural response to increasing load factors is visualized using:

- `plots/load_factor_stress.png` – Bending stress versus load factor, including the assumed yield-strength reference.
- `plots/load_factor_fos.png` – Factor of safety versus load factor, including the FOS = 1.0 reference.
- `results/load_factor_study.csv` – Numerical sensitivity study results.

## 7. Results Visualization and Dashboard

An interactive dashboard was developed using Streamlit, Pandas and Plotly.

The dashboard presents the aerodynamic optimization and structural analysis results in a consolidated interface.

### 7.1 Dashboard Features

- Baseline versus optimized aerodynamic performance.
- Drag reduction and lift-to-drag ratio comparison.
- Wing structural performance metrics.
- Factor of safety and bending stress.
- Tip deflection and spar mass.
- Wing lift distribution and bending moment plots.
- Bending stress versus load factor.
- Factor of safety versus load factor.

The dashboard reads the analysis results from CSV files stored in the project directory.

### 7.2 Software and Technologies

| Tool | Application |
|---|---|
| Python | Main programming language |
| OpenMDAO | Multidisciplinary optimization framework |
| NumPy | Numerical calculations |
| SciPy | Numerical and optimization support |
| Pandas | Data processing and CSV handling |
| Matplotlib | Engineering plots |
| Plotly | Interactive graphs |
| Streamlit | Dashboard development |
| Git and GitHub | Version control and project hosting |

## 8. Project Structure

The project is organized into the following main directories:

- `src/` – Python analysis and dashboard scripts.
- `data/` – Input data directory.
- `results/` – Generated CSV result files.
- `plots/` – Generated engineering plots.
- `docs/` – Project documentation and technical report.
- `.venv/` – Python virtual environment.

## 9. Engineering Limitations

The current project is a preliminary conceptual analysis. The following limitations must be considered:
- Aircraft mass is assumed as 60,000 kg; its mass basis is unverified.
- Calculated wing spar mass (7,801.92 kg for both wings) is reported separately.
- Spar mass is not added to aircraft mass because the existing mass breakdown is unavailable.
- Aircraft mass closure has not been completed.

1. The aerodynamic model uses a simplified parabolic drag polar.
2. The aircraft geometry is represented using basic design parameters.
3. The structural model uses simplified spar geometry and material assumptions.
4. The aerodynamic and structural modules are sequentially connected, not fully coupled through structural mass and deformation feedback.
5. The model does not include detailed finite element analysis.
6. Aeroelastic effects, fatigue, buckling, dynamic loads and detailed stress concentrations are not evaluated.
7. The assumed structural material properties require validation.
8. The calculated structural results are not a substitute for a complete aircraft structural substantiation process.

### 9.1 Validation Evidence

The conceptual model's saved results passed six computational checks. The structural model and load-factor study were rerun in a temporary copy and matched the saved CSV results.

| Area | Evidence and status |
|---|---|
| Aircraft mass | [Mass ledger](project_mass_ledger.md) contains illustrative 60,000 kg scenarios. Actual mass closure remains unverified. |
| Reference geometry | [Validation gap assessment](validation_gap_assessment.md) records the differences between the project and E195-E2 reference dimensions. |
| Material | [Material property evidence](material_property_evidence.md) provides a typical yield-strength comparison. The actual material and allowables remain unverified. |
| Spar geometry | [Spar geometry evidence](spar_geometry_evidence.md) checks the volume arithmetic for the assumed solid sections. Physical dimensions remain unverified. |
| Bending and deflection | [Bending evidence](bending_calculation_evidence.md) and [tip deflection evidence](tip_deflection_evidence.md) compare the model with independent calculations. |
| Load sharing | [Load-sharing assessment](load_sharing_assessment.md) illustrates sensitivity to hypothetical splits. Actual load paths remain unverified. |
| Structural validation | [Structural assessment](structural_validation_assessment.md) records the six checks and remaining gaps. [Buckling, torsion and fatigue assessment](buckling_torsion_fatigue_assessment.md) identifies missing evidence. |

The calculations support the conceptual model under its stated assumptions. Detailed physical validation and structural compliance remain open.

The [actual aircraft reference comparison](actual_aircraft_reference_validation.md) records the E195-E2 reference limits and the differences in geometry. The 60,000 kg mass and operating mass remain assumptions. The conditional mass scenarios do not verify a real aircraft weight-and-balance statement.

## 10. Future Improvements

Possible future developments include:

- Introduce a more detailed wing geometry and airfoil model.
- Include structural mass in the aircraft weight calculation.
- Develop a coupled aero-structural optimization loop.
- Add structural sizing and design-variable optimization.
- Perform detailed finite element analysis using suitable engineering software.
- Evaluate buckling, fatigue and aeroelastic effects.
- Validate the model against trusted reference data.

## 11. Conclusion

This project developed a Python-based conceptual framework for aircraft aerodynamic optimization and preliminary wing structural analysis.

The OpenMDAO optimization reduced the calculated aerodynamic drag by approximately 2.26% while satisfying the minimum lift constraint.

The structural analysis evaluated bending stress, tip deflection and factor of safety. The load factor sensitivity study identified a reduction in structural safety margin as the applied loading increased. Under the model's equal-load-sharing assumption for two spars, the calculated factor of safety is approximately 1.505 at load factor 2.0.

The project demonstrates the use of computational tools for preliminary aircraft design studies and provides a foundation for future development of a more comprehensive multidisciplinary optimization framework.

**Project Status:** Conceptual computational study – not a validated or certified aircraft design.
