
# AIRCRAFT MDAO PROJECT
# Central Aircraft Design Input Parameters

# Aircraft identification
AIRCRAFT_NAME = "Concept Aircraft"

# Geometry
WING_SPAN = 28.0                 # m
WING_AREA = 92.0                 # m^2

# Aircraft mass
# IMPORTANT:
# Mass basis has not yet been verified.
# Do not add calculated spar mass until mass accounting is confirmed.
AIRCRAFT_MASS = 60000.0          # kg
AIRCRAFT_MASS_BASIS = "UNVERIFIED"

# Flight conditions
CRUISE_VELOCITY = 230.0          # m/s
ALTITUDE = 10000.0               # m
AIR_DENSITY = 0.4135             # kg/m^3

# Aerodynamic parameters
LIFT_COEFFICIENT = 0.6
ZERO_LIFT_DRAG_COEFFICIENT = 0.02
OSWALD_EFFICIENCY = 0.8

# Gravity
GRAVITY = 9.81                   # m/s^2


if __name__ == "__main__":
    print("\n===== AIRCRAFT DESIGN INPUTS =====")
    print("Aircraft:", AIRCRAFT_NAME)
    print("Wing Span:", WING_SPAN, "m")
    print("Wing Area:", WING_AREA, "m^2")
    print("Aircraft Mass:", AIRCRAFT_MASS, "kg")
    print("Mass Basis:", AIRCRAFT_MASS_BASIS)
    print("Cruise Velocity:", CRUISE_VELOCITY, "m/s")
    print("Altitude:", ALTITUDE, "m")
    print("Air Density:", AIR_DENSITY, "kg/m^3")
    print("Gravity:", GRAVITY, "m/s^2")
