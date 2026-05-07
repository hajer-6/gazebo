from setuptools import setup
import os
from glob import glob

package_name = 'movement_control'

setup(
    name=package_name,
    version='0.0.0',
    packages=[package_name],
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
        (os.path.join('share', package_name, 'config'), glob('config/*.json')),
        (os.path.join('share', package_name, 'launch'), glob('launch/*.py')),
        (os.path.join('share', package_name, 'msg'), glob('msg/*.msg')),  
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='hajer',
    maintainer_email='hajerehab7@gmail.com',
    description='TODO: Package description',
    license='TODO: License declaration',
    tests_require=['pytest'],
    entry_points={
        'console_scripts': [
            'joy_stick4 = movement_control.joy_stick4:main',
            'joy_controller = movement_control.joy_controller:main',
            'keyboard = movement_control.keyboard:main',
            'keyboard_gazebo = movement_control.keyboard_gazebo:main',
            'movement = movement_control.movement:main',
            'movement_node = movement_control.movement:main',
            'joy_controller_node = movement_control.joy_controller:main',
            'jump = movement_control.jump:main',
        ],
    },
)
