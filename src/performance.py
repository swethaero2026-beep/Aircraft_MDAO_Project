# AIRCRAFT PERFORMANCE ANALYSIS

from aircraft_inputs import AIRCRAFT_MASS, CRUISE_VELOCITY
from aerodynamic import drag

GRAVITY = 9.81

# Aircraft Weight
weight = AIRCRAFT_MASS * GRAVITY

# Thrust Required
thrust_required = drag

# Power Required
power_required = drag * CRUISE_VELOCITY

print("\n--- AIRCRAFT PERFORMANCE ANALYSIS ---")
print(f"Aircraft Weight: {weight:.2f} N")
print(f"Thrust Required: {thrust_required:.2f} N")
print(f"Power Required: {power_required / 1000:.2f} kW")