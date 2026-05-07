import numpy as np
from scipy.spatial.transform import Rotation as R

# Define a quaternion (x, y, z, w)
# Note: SciPy's default is scalar-last (x, y, z, w)
quaternion = np.array([0.0, 0.707, 0.0, 0.707])

# Create a Rotation object from the quaternion
rotation = R.from_quat(quaternion)

# Convert to Euler angles (roll, pitch, yaw) in radians
# The order of angles can be specified, e.g., 'xyz', 'zyx'
euler_angles_radians = rotation.as_euler('xyz')

# Convert to degrees if desired
euler_angles_degrees = np.degrees(euler_angles_radians)

print(f"Quaternion: {quaternion}")
print(f"Euler angles (radians, XYZ order): {euler_angles_radians}")
print(f"Euler angles (degrees, XYZ order): {euler_angles_degrees}")