from setuptools import setup
import os
from glob import glob

package_name = 'shato'

setup(
    name=package_name,
    version='0.0.0',
    packages=[package_name],
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
        # This line installs all files inside the 'launch' directory
        (os.path.join('share', package_name, 'launch'), glob('launch/*.py')),
        

        (os.path.join('share', package_name, 'world'), glob('world/*.sdf')),
        (os.path.join('share', package_name, 'world'), glob('world/*.xacro')),
        (os.path.join('share', package_name, 'world/parts'), glob('world/parts/*.xacro')),
        # Install all robot description files (xacro, urdf, sdf, etc.)
        (os.path.join("share", package_name, "robot/shato"), glob("robot/shato/*")),
        (os.path.join("share", package_name, "robot/r1"), glob("robot/r1/*")),
        (os.path.join("share", package_name, "robot/test_robot"), glob("robot/test_robot/*")),
        # Install meshes used by the robot
        (os.path.join("share", package_name, "meshes"), glob("meshes/*.dae")),
        (os.path.join("share", package_name, "meshes"), glob("meshes/*.STL")),
        (os.path.join("share", package_name, "meshes"), glob("meshes/*.stl")),
        # Install RViz config
        (os.path.join("share", package_name, "rviz"), glob("rviz/*.rviz")),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='mora',
    maintainer_email='mrwk639@gmail.com',
    description='TODO: Package description',
    license='TODO: License declaration',
    tests_require=['pytest'],
    entry_points={
        'console_scripts': [
            'imu_converter = shato.imu_converter:main',
             'jumpSequence = shato.jumpSequence:main',
             'jump = shato.jump:main',
             'odomJump = shato.odomJump:main',
        ],
    },
)