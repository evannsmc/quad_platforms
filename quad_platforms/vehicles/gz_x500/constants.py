import os

# GZ_X500_EXACT=1 selects the values of the current PX4 gz_x500 model instead of
# the tuned ones below: body plus rotors, and SIM_GZ_EC_MIN/MAX = 150/1000 rad/s.
EXACT: bool = os.environ.get('GZ_X500_EXACT') == '1'

# The simulated vehicle is this many percent heavier than the controllers believe
MASS_ERROR: float = float(os.environ.get('GZ_X500_MASS_ERROR', 0.0))

MASS: float = (2.0643 if EXACT else 1.95) / (1.0 + MASS_ERROR / 100.0) # (kg) effective dynamical mass of the X500 in Gazebo SITL
