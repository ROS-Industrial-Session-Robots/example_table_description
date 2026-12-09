# example_table_description

![RViz example](doc/table_rviz.png)

<p align="center">
  <a href="https://github.com/ROS-Industrial-Session-Robots/example_table_description/actions/workflows/test.yml">
    <img src="https://github.com/ROS-Industrial-Session-Robots/example_table_description/actions/workflows/test.yml/badge.svg" alt="URDF integrity">
  </a>
  <a href="https://github.com/ROS-Industrial-Session-Robots/example_table_description/actions/workflows/ros-humble.yml">
    <img src="https://github.com/ROS-Industrial-Session-Robots/example_table_description/actions/workflows/ros-humble.yml/badge.svg" alt="ROS 2 Humble">
  </a>
  <a href="https://github.com/ROS-Industrial-Session-Robots/example_table_description/actions/workflows/ros-jazzy.yml">
    <img src="https://github.com/ROS-Industrial-Session-Robots/example_table_description/actions/workflows/ros-jazzy.yml/badge.svg" alt="ROS 2 Jazzy">
  </a>
  <a href="https://github.com/ROS-Industrial-Session-Robots/example_table_description/actions/workflows/ros-lyrical.yml">
    <img src="https://github.com/ROS-Industrial-Session-Robots/example_table_description/actions/workflows/ros-lyrical.yml/badge.svg" alt="ROS 2 Lyrical">
  </a>
</p>

Table description assets.

This package also contains a small example with tabletop reference frames:

```bash
ros2 launch example_table_description view_table_example.launch.py
```


## Tests

Needs a sourced ROS 2 install (xacro resolves `$(find example_table_description)`):

```bash
sudo apt install liburdfdom-tools   # provides check_urdf
python3 -m pytest tests
```

Installed-package smoke check (sourced workspace after `colcon build`):

```bash
./scripts/check_ros_package.sh
```
