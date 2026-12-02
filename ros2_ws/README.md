# Workspace

Put your ROS 2 packages in `src/`. The container sees this folder as `/home/ubuntu/ros2_ws/src`.

```
cd /home/ubuntu/ros2_ws/src
ros2 pkg create --build-type ament_python my_package
cd /home/ubuntu/ros2_ws
colcon build --symlink-install
```

Open a new terminal after a build. `build/`, `install/` and `log/` stay in a Docker volume, not here.
