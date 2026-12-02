# ROS 2 sandbox

ROS 2 Jazzy, Gazebo Harmonic and RViz in Docker, with a full desktop in your browser.
Made for courses: one setup for Linux, Windows and macOS, with cameras, serial boards,
Wi-Fi boards, lidars and depth cameras.

## 1. Install Docker

| System | Install | Notes |
| --- | --- | --- |
| Linux | [Docker Engine](https://docs.docker.com/engine/install/) with the compose plugin | Add yourself to the `docker` group, then log out and in: `sudo usermod -aG docker $USER` |
| Windows 10/11 | [Docker Desktop](https://docs.docker.com/desktop/setup/install/windows-install/) with the WSL 2 backend | Keep this project in a short path without spaces, for example `C:\ros2_sandbox` |
| macOS | [Docker Desktop](https://docs.docker.com/desktop/setup/install/mac-install/) | Intel and Apple Silicon. In Settings > Resources give Docker at least 4 CPUs and 8 GB memory |

Needed: about 20 GB of free disk space and 8 GB of memory.

## 2. Start

Open a terminal in this folder (Windows: PowerShell).

```
docker compose up -d
```

The first start downloads the ready image (several GB). If none is published for this copy of
the project, Docker builds it instead: 10 to 30 minutes. Then:

| What | How |
| --- | --- |
| Desktop | Open http://localhost:6080 in a browser. Or a VNC viewer on `localhost:5900` |
| Terminal | The desktop opens one. From your computer: `docker compose exec ros bash` |
| Check the setup | `docker compose exec ros lab doctor` prints a fix for each problem |
| Stop | `docker compose stop` |
| Start again | `docker compose up -d` |

User and password in the container: `ubuntu`. `sudo` asks no password.

## 3. Work

Your packages go in `ros2_ws/src` on your computer. The container sees the same folder as
`/home/ubuntu/ros2_ws/src`, so you can edit with any editor on your computer.

```
cd /home/ubuntu/ros2_ws/src
ros2 pkg create --build-type ament_python my_package
cd /home/ubuntu/ros2_ws
colcon build --symlink-install
```

Open a new terminal after a build.

Copy and paste work between the desktop and your computer: allow clipboard access when the
browser asks. In the desktop's terminal the keys are Ctrl+Shift+C and Ctrl+Shift+V.

The desktop has Firefox, RViz, Gazebo, rqt and a serial terminal (`cutecom`). Text in any
language displays correctly (UTF-8, Noto fonts). Clock: set `TZ` in `.env`.

## 4. Devices

Cameras and serial ports of your computer appear in the container under their usual names:
`/dev/video0`, `/dev/ttyUSB0`, `/dev/ttyACM0`. Devices plugged in later appear within 2 seconds.
This is so on Linux. Windows and macOS reach devices in other ways: section 5.

| Device | Start |
| --- | --- |
| USB camera | `lab camera`, then `ros2 run rqt_image_view rqt_image_view`. OpenCV: `cv2.VideoCapture(0)` |
| Camera on Windows or macOS | `lab webcam`, then open http://localhost:6081 on your computer and allow the camera. Same topic `/image_raw`. OpenCV: `cv2.VideoCapture("http://localhost:6081/stream")` |
| Serial board, your own protocol | `lab serial /dev/ttyUSB0 115200`, or `cutecom`, or `pyserial` in your node |
| Serial board, micro-ROS | `docker compose --profile serial up -d`. Ports and baud rate: `.env` |
| Wi-Fi board, micro-ROS | Point the board at `<your computer's IP>:8888` (UDP). The agent always runs |
| Wi-Fi board, your own protocol | UDP ports 9000-9009 reach the container. Bind your node to `0.0.0.0` |
| RPLIDAR | `ros2 launch rplidar_ros view_rplidar.launch.py serial_port:=/dev/ttyUSB0` |
| Hokuyo lidar | `ros2 run urg_node urg_node_driver --ros-args -p serial_port:=/dev/ttyACM0` |
| GPS (NMEA) | `ros2 run nmea_navsat_driver nmea_serial_driver --ros-args -p port:=/dev/ttyUSB0` |
| Dynamixel servos | `dynamixel_sdk` library, port `/dev/ttyUSB0` |
| IMU | `imu_tools` (filters, RViz plugin). The board driver is your own node |
| RealSense * | `ros2 launch realsense2_camera rs_launch.py` |
| OAK-D * | `ros2 launch depthai_ros_driver camera.launch.py` |
| Orbbec * | `ros2 launch orbbec_camera astra.launch.py` (one launch file per model) |
| Joystick, gamepad * | `ros2 run joy joy_node` |

\* Linux only, and only when started with `compose.usb.yaml` (section 7).

One program per serial port: stop the micro-ROS serial agent before you open the same port
with `lab serial`. The agent itself uses the names `/hostdev/ttyUSB0`, `/hostdev/ttyACM0`.

Is my device seen? `lsusb`, `ls /dev/ttyUSB* /dev/ttyACM* /dev/video*`, `lab doctor`.

Other drivers: `sudo apt install ros-jazzy-...`. They are kept (section 6).

## 5. Your system: what works where

| | Linux | Windows | macOS |
| --- | --- | --- | --- |
| Desktop, ROS 2, Gazebo, RViz | Yes | Yes | Yes |
| Wi-Fi boards (UDP) | Yes | Yes, allow it in the firewall | Yes |
| USB serial devices | Yes | With usbipd | Over TCP: `lab serial-net` |
| USB camera as `/dev/video0` | Yes | Usually no | No |
| Camera through the browser (`lab webcam`) | Yes | Yes | Yes |
| Depth cameras, joysticks | With `compose.usb.yaml` | No | No |
| `compose.lan.yaml`, `compose.x11.yaml` | Yes | No | No |

### Linux

- Not Debian or Ubuntu (Fedora, Arch): the device groups have other numbers. Copy
  `.env.example` to `.env` and set `DIALOUT_GID` and `VIDEO_GID`.
- Your user id is not 1000 (`id -u`): the container cannot write to the workspace.
  Run `sudo chown -R 1000:1000 ros2_ws/src` in this folder.

### Windows

- USB devices: install [usbipd-win](https://learn.microsoft.com/windows/wsl/connect-usb).
  In PowerShell as administrator, after every plug-in:
  ```
  usbipd list
  usbipd bind --busid <BUSID>
  usbipd attach --wsl --busid <BUSID>
  ```
  Tired of repeating it: `usbipd attach --wsl --auto-attach --busid <BUSID>` in a window you
  leave open attaches the device again after every replug.
- USB cameras need a WSL kernel with camera drivers, which the standard one does not have.
  Use `lab webcam` instead (section 4): your browser reads the camera and sends it to ROS.
  If the picture stops, keep the camera page in its own window, not in a hidden tab.
- Wi-Fi boards: when Windows asks, allow Docker Desktop on private networks. If the board
  does not connect, add an inbound firewall rule for UDP port 8888.
- Get the project with `git clone`. Do not save files in `docker/` with Windows line endings.

### macOS

- USB serial boards: Docker cannot reach USB on a Mac, so the port travels over TCP.
  On the Mac (once: `brew install socat`; port name from `ls /dev/cu.*`; the baud rate is set here):
  ```
  socat TCP-LISTEN:5760,reuseaddr,fork FILE:/dev/cu.usbserial-XXXX,b115200,raw,echo=0
  ```
  In the container: `lab serial-net`. The board is now `/dev/ttyNET0`: `lab serial /dev/ttyNET0`,
  `pyserial`, lidar and GPS drivers. Not possible this way: flashing boards (do it on the Mac),
  and the `agent-serial` container (micro-ROS: use Wi-Fi boards).
- Docker cannot reach the built-in camera or other USB devices on a Mac.
  Camera: `lab webcam` (section 4), built-in and USB cameras both work.
- Gazebo and RViz render without the graphics card: keep simulation worlds small.

## 6. What is kept

| Action | Result |
| --- | --- |
| `docker compose stop`, `start`, `restart`, computer reboot | Everything in the container is kept |
| `docker compose down`, or `up -d` after a change in `compose.yaml` or `.env` | New container. Kept: workspace, build results, home folder, `pip install` packages. `apt install` packages are installed again automatically (needs internet if the downloads are no longer cached) |
| `docker compose up -d --build` after a change in `docker/` | The same, on the new image |
| `docker compose down -v` | Everything is deleted except `ros2_ws/src` |

To keep **every** change through a new container (files in `/etc`, manual installs), save the
container as the image first:

```
docker compose commit ros ghcr.io/albertmaharjan94/ros2-docker-sandbox:jazzy
docker compose up -d
```

`docker compose up -d --build` or `docker compose pull` returns to the clean image and drops what `commit` saved.

Commands to run at every start (your own services or nodes): put them in
`/home/ubuntu/.lab-startup.sh`. The container has no systemd, so `systemctl` does not work.

## 7. Options

Settings: copy `.env.example` to `.env`, edit, then `docker compose up -d`.

| File | Use | Start with |
| --- | --- | --- |
| `compose.lan.yaml` | Linux. Share topics with other computers and robots on the network. Give each student a different `ROS_DOMAIN_ID` | `docker compose -f compose.yaml -f compose.lan.yaml up -d` |
| `compose.usb.yaml` | Linux. Depth cameras and joysticks. Read the security note at the top of the file | `docker compose -f compose.yaml -f compose.usb.yaml up -d` |
| `compose.x11.yaml` | Linux. Program windows on your own screen instead of the browser | See the top of the file |

Several files can be combined: add one `-f` per file.

## 8. Problems

| Problem | Fix |
| --- | --- |
| Anything | `docker compose exec ros lab doctor` |
| `port is already allocated` | Another program uses port 6080, 6081, 5900, 8765 or 8888. Stop it, or change the left number of the port in `compose.yaml` |
| Copy and paste does nothing | Open the desktop as `http://localhost:6080`, not through an IP address, and allow clipboard access. Chrome and Edge work best |
| Black or frozen desktop | `docker compose restart ros` |
| `Permission denied` on a serial port or camera | Linux: see section 5. `lab doctor` prints the group number to set |
| Board on Wi-Fi does not appear | Same network, same `ROS_DOMAIN_ID`, firewall allows UDP 8888 |
| Build stops with a download error | Run `docker compose up -d --build` again: finished steps are not repeated |

## For teachers

- Add course packages for everyone to `docker/Dockerfile`, before the "Persistence" step.
- Ready image: GitHub builds and publishes it for Intel/AMD and ARM when `docker/` changes on
  `main` (`.github/workflows/image.yml`; one-time step at the top of that file). Students then
  only download. Your own fork: change the name after `image:` in `compose.yaml` to match.
  Students get a newer image with `docker compose pull`, then `docker compose up -d`.
- No internet in class: hand the image out as a file. `docker save ghcr.io/albertmaharjan94/ros2-docker-sandbox:jazzy | gzip > ros2-sandbox.tar.gz`,
  then `docker load -i ros2-sandbox.tar.gz` on each computer. A file made this way runs only on
  the processor type it was saved on (Intel/AMD or ARM).
- Security: the desktop has no password and listens on this computer only (`127.0.0.1`).
  Do not open ports 6080 and 5900 to a network.

## Files

| File | Content |
| --- | --- |
| `compose.yaml` | The containers: `ros` (desktop), `agent-udp`, `agent-serial` |
| `compose.*.yaml` | Options, section 7 |
| `.env.example` | Settings |
| `docker/Dockerfile` | The image |
| `.github/workflows/image.yml` | Publishes the ready image |
| `docker/start-desktop.sh` | Starts the desktop in the container |
| `docker/lab`, `docker/lab-help.txt` | The `lab` command and the help text of every terminal |
| `docker/lab-webcam` | `lab webcam`: camera through the browser |
| `docker/clipboard.js` | Copy and paste for the browser desktop |
| `docker/99lab-packages` | Records `apt install` packages |
| `docker/99-ros2-sandbox.rules` | Linux host rule for `compose.usb.yaml` |
| `ros2_ws/src` | Your packages. `camera_test.py` is a camera check |
