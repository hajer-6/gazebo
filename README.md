# Robocon 2026 Simulation with Shato Robot

This project simulates the Robocon 2026 competition map using Gazebo, featuring the Shato robot. The simulation is built with ROS2 and provides a complete environment for testing and development.

## Overview

- **Simulation Environment**: Gazebo with Robocon 2026 map
- **Robot**: Shato
- **Framework**: ROS2 (
- **Launch Method**: Single-command ROS2 launch system
- 
## Prerequisites

- ROS2 (jazzy)
- Gazebo (harmonic)
- ROS2-Gazebo bridge packages
- Required ROS2 dependencies for the shato package
<img width="410" height="230" alt="image" src="https://github.com/user-attachments/assets/9256a0c9-6aa7-4df5-a2a4-1b9e4cef6cd5" />

## Installation

1. Clone the repository into your ROS2 workspace:
```bash
cd ~/ros2_ws/src
git clone <repo-url>
```
2.Build workspace
```
cd ~/ros2_ws
colcon build --packages-select shato
source install/setup.bash
```
3.run comand line 
```
ros2 launch shato shato.launch.py
