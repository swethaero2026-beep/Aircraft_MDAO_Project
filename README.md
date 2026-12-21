# Aircraft Multidisciplinary Design Analysis and Optimization (MDAO)
## 1. Project Overview
A Python-based conceptual aircraft design and analysis project integrating aerodynamic optimization, wing structural analysis, and load factor sensitivity studies.
The aerodynamic optimization is implemented using OpenMDAO. Structural calculations are performed using Python and NumPy.
## 2. Project Objectives
- Aerodynamic lift and drag analysis
- Lift-constrained drag optimization
- Wing structural analysis
- Bending stress and deflection calculations
- Load factor sensitivity analysis
- Baseline versus optimized performance comparison
- Interactive performance dashboard
## 3. Technologies Used
- Python 3.13
- OpenMDAO
- NumPy
- SciPy
- Pandas
- Matplotlib
- Plotly
- Streamlit
## 4. Aircraft Configuration
| Parameter | Value |
|---|---:|
| Wing Span | 28 m |
| Wing Area | 92 m² |
| Aircraft Mass | 60,000 kg (assumed, unverified) |
**Mass Assumption:** The aircraft mass of 60,000 kg is a conceptual assumed input and has not been validated through a detailed aircraft weight estimation or mass breakdown.
| Cruise Velocity | 230 m/s |
| Air Density | 0.4135 kg/m³ |
## 5. Aerodynamic Optimization Results
| Parameter | Baseline | Optimized |
|---|---:|---:|
| Lift (N) | 603726.54 | 588600.00 |
| Drag (N) | 37037.33 | 36200.42 |
| CL | 0.600 | 0.585 |
| CD | 0.03681 | 0.03598 |
| L/D | 16.3005 | 16.2595 |
Drag reduction: 2.26%
The optimization reduces drag while satisfying the specified lift constraint.
## 6. Wing Structural Analysis
| Parameter | Result |
|---|---:|
| Bending Stress | 107.64 MPa |
| Factor of Safety | 3.010 |
| Tip Deflection | 0.375 m |
| Stress Margin | 216.36 MPa |
| Spar Mass per Wing | 3900.96 kg |
| Total Spar Mass, Both Wings | 7801.92 kg |
| Root Bending Moment | 1748617.99 N.m |
## 7. Load Factor Sensitivity Study
| Load Factor | Stress (MPa) | Factor of Safety | Tip Deflection (m) |
|---|---:|---:|---:|
| 1.0 | 107.64 | 3.010 | 0.375 |
| 1.5 | 161.46 | 2.007 | 0.563 |
| 2.0 | 215.28 | 1.505 | 0.751 |
Spar mass per wing remains constant at 3900.96 kg in the current model.
At load factor 2.0, the calculated factor of safety is approximately 1.505 under the equal-load-sharing assumption for two spars.
## 8. Interactive Dashboard
The Streamlit dashboard presents:
- Baseline versus optimized aircraft performance
- Aerodynamic comparison graphs
- Structural performance metrics
- Wing lift distribution
- Wing bending moment distribution
## 9. Project Structure
- src/ - Python source code
- data/ - Input data directory
- results/ - CSV analysis outputs
- plots/ - Generated graphs
- docs/ - Project documentation
## 10. Generated Analysis Outputs
- aircraft_mdao_results.csv
- load_factor_study.csv
- Stress comparison graph
- Factor of Safety graph
## 11. Limitations

This project is a conceptual educational aircraft analysis model.

- Aerodynamic modelling uses simplified assumptions.
- Wing structural analysis uses an idealized elliptical lift distribution.
- The structural model assumes two identical spars share the bending moment equally.
- Equal load sharing has not been independently validated against an actual wing structural layout.
- Material properties and spar dimensions are assumed and require supporting references.
- Structural analysis considers bending stress but does not independently validate buckling, fatigue, torsion, or joint strength.
- Tip deflection requires further assessment against an established allowable limit.
- Factor of Safety is approximately 3.01 at load factor 1.0 and 1.505 at load factor 2.0, based on the assumed equal-load-sharing model and yield strength.
- Aircraft mass of 60,000 kg remains unverified.
- Aerodynamic and structural models require further validation.
- Results are not validated for flight certification or aircraft production.
## 12. Future Improvements
- Structural weight optimization
- Improved aerodynamic modelling
- Structural stiffness improvement
- Advanced multidisciplinary optimization
- Model validation
- Improved aircraft performance analysis
## 13. Running and Checking the Project

From the project directory in PowerShell, create the environment if needed and install dependencies.

    python -m venv .venv
    .\.venv\Scripts\python.exe -m pip install -r requirements.txt

Run the integrated analysis and load-factor study.

    .\.venv\Scripts\python.exe -m src.run_integrated_analysis
    .\.venv\Scripts\python.exe -m src.load_factor_study

Launch the dashboard or check the saved structural results.

    .\.venv\Scripts\python.exe -m streamlit run src/dashboard.py
    .\.venv\Scripts\python.exe -B -m unittest discover -s tests -p "test_structural_validation.py" -v

## 14. Validation Evidence

The [technical report](docs/aircraft_mdao_final_report.md) links the [structural assessment](docs/structural_validation_assessment.md) and supporting evidence. The computational checks cover the conceptual model. Actual aircraft mass, material, geometry and physical structural validation remain unverified.


## Author
Swetha M
B.E. Aeronautical Engineering
