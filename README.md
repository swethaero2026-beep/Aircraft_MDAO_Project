

# Aircraft Multidisciplinary Design Analysis and Optimization (MDAO)

## Project Overview
A Python-based aircraft conceptual design analysis and optimization project integrating aerodynamic performance, wing structural analysis, and multidisciplinary design optimization using OpenMDAO.

## Project Objectives
- Aerodynamic lift and drag analysis
- Lift-constrained drag optimization
- Wing structural analysis
- Load factor sensitivity analysis
- Integrated aerodynamic and structural analysis
- Interactive performance dashboard

## Technologies Used
- Python 3.13
- OpenMDAO
- NumPy
- SciPy
- Pandas
- Matplotlib
- Plotly
- Streamlit

## Aircraft Configuration
- Wing Span: 28 m
- Wing Area: 92 m²
- Aircraft Mass: 60,000 kg
- Cruise Velocity: 230 m/s
- Air Density: 0.4135 kg/m³

## Aerodynamic Optimization Results

| Parameter | Baseline | Optimized |
|---|---:|---:|
| Lift (N) | 603726.54 | 588600.00 |
| Drag (N) | 37037.33 | 36200.42 |
| CL | 0.600 | 0.585 |
| CD | 0.03681 | 0.03598 |
| L/D | 16.3005 | 16.2595 |

Drag reduction: 2.26%

## Structural Analysis Results
- Bending Stress: 215.28 MPa
- Factor of Safety: 1.505
- Tip Deflection: 0.751 m
- Stress Margin: 108.72 MPa
- Spar Mass: 3900.96 kg

## Load Factor Sensitivity Study

| Load Factor | Stress (MPa) | Factor of Safety |
|---|---:|---:|
| 1.0 | 215.28 | 1.505 |
| 1.5 | 322.92 | 1.003 |
| 2.0 | 430.56 | 0.753 |

## Dashboard
Interactive Streamlit dashboard displaying:
- Baseline vs optimized performance
- Aerodynamic comparison graphs
- Structural performance metrics
- Wing lift distribution
- Wing bending moment distribution

## Project Structure
- src/ - Python source code
- results/ - CSV analysis outputs
- plots/ - Generated graphs
- docs/ - Project documentation

## Limitations
This project is a conceptual educational analysis model.

- Simplified aerodynamic and structural models.
- Structural validation is limited to the assumed model.
- Factor of Safety falls below 1 at load factor 2.0.
- Tip deflection requires further assessment.
- Drag decreases, but L/D also decreases slightly.
- Results are not validated for flight certification or real aircraft production.

## Future Improvements
- Structural weight optimization
- Improved aerodynamic modelling
- Model validation
- Advanced multidisciplinary optimization
- Structural stiffness improvement

## Author
Swetha M  
B.E. Aeronautical Engineering
