# AIRCRAFT MDAO PROJECT
# Aircraft Design Input Parameters

# Aircraft Basic Parameters

AIRCRAFT_NAME = "Concept Aircraft"

WING_SPAN = 28.0          # metres
WING_AREA = 92.0          # square metres
AIRCRAFT_MASS = 60000.0   # kg

# Flight Conditions

CRUISE_VELOCITY = 230.0   # m/s
ALTITUDE = 10000.0        # metres
AIR_DENSITY = 0.4135      # kg/m^3

# Aerodynamic Parameters

LIFT_COEFFICIENT = 0.6
ZERO_LIFT_DRAG_COEFFICIENT = 0.02
OSWALD_EFFICIENCY = 0.8

print("Aircraft Design Inputs Loaded Successfully")
print("Aircraft:", AIRCRAFT_NAME)
print("Wing Span:", WING_SPAN, "m")
print("Wing Area:", WING_AREA, "m^2")
print("Aircraft Mass:", AIRCRAFT_MASS, "kg")
