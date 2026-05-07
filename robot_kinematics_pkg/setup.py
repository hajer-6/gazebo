from setuptools import setup, find_packages
import os
from glob import glob

package_name = 'robot_kinematics_pkg'

setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages',
         ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
        (os.path.join('share', package_name, 'scripts'), glob('scripts/*.py')),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='your_name',
    maintainer_email='your_email@example.com',
    description='My robot kinematics package',
    license='Apache License 2.0',
    tests_require=['pytest'],
    entry_points={
        'console_scripts': [
            
            'kinematics = robot_kinematics_pkg.kinematics:main',
            'kinematics2 = robot_kinematics_pkg.kinematics2:main',
            'omni4_kin = robot_kinematics_pkg.omni4_kin:main',
            'mecanum_kin = robot_kinematics_pkg.mecanum_kin:main',
            'diff_kin = robot_kinematics_pkg.diff_kin:main',
            'omni3_kin = robot_kinematics_pkg.omni3_kin:main',
            'mecanum_invers = scripts.mecanum_invers:main',
            'mecanum_forward = scripts.mecanum_forward:main',
            'diff_forward = scripts.diff_forward:main',
            'diff_invers = scripts.diff_invers:main',
            'omni4_forward = scripts.omni4_forward:main',
            'omni4_invers = scripts.omni4_invers:main',
            'omni3_forward = scripts.omni3_forward:main',
            'omni3_invers = scripts.omni3_invers:main',
            'Ros_node = scripts.Ros_node:main',
        ],
    },
)
