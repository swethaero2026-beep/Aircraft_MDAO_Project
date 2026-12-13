# AIRCRAFT AERODYNAMIC ANALYSIS

import numpy as np

from aircraft_inputs import (
    WING_AREA,
    WING_SPAN,
    CRUISE_VELOCITY,
    AIR_DENSITY,
    LIFT_COEFFICIENT,
    ZERO_LIFT_DRAG_COEFFICIENT,
    OSWALD_EFFICIENCY,
)

# Dynamic Pressure
dynamic_pressure = 0.5 * AIR_DENSITY * CRUISE_VELOCITY**2

# Lift Calculation
lift = dynamic_pressure * WING_AREA * LIFT_COEFFICIENT

# Parabolic drag polar, matching the MDAO aerodynamic component
aspect_ratio = WING_SPAN**2 / WING_AREA
drag_coefficient = ZERO_LIFT_DRAG_COEFFICIENT + (
    LIFT_COEFFICIENT**2
    / (np.pi * OSWALD_EFFICIENCY * aspect_ratio)
)
drag = dynamic_pressure * WING_AREA * drag_coefficient

# Lift-to-Drag Ratio
lift_to_drag = lift / drag

print("\n--- AERODYNAMIC ANALYSIS ---")
print(f"Dynamic Pressure: {dynamic_pressure:.2f} Pa")
print(f"Lift: {lift:.2f} N")
print(f"Drag: {drag:.2f} N")
print(f"Lift-to-Drag Ratio: {lift_to_drag:.2f}")
