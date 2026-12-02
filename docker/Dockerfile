# ROS 2 Jazzy + Gazebo Harmonic + RViz (desktop-full) with a browser desktop (noVNC).
# Official multi-arch base: runs natively on Intel/AMD and on Apple Silicon.
FROM ros:jazzy-ros-base

RUN apt-get update && apt-get install -y --no-install-recommends \
      vim ros-jazzy-desktop-full \
      tigervnc-standalone-server novnc websockify xfce4 xfce4-terminal dbus-x11 \
      ros-jazzy-teleop-twist-keyboard ros-jazzy-foxglove-bridge python3-pytest python3-matplotlib python3-serial \
    && rm -rf /var/lib/apt/lists/*

# Device tools: camera driver and v4l2-ctl, serial monitors (terminal and window), network checks, sudo.
RUN apt-get update && apt-get install -y --no-install-recommends \
      ros-jazzy-v4l2-camera v4l-utils picocom cutecom socat \
      netcat-openbsd iputils-ping iproute2 x11-xserver-utils sudo nano \
    && rm -rf /var/lib/apt/lists/*

# Drivers for common robot devices. Lidar: RPLIDAR, Hokuyo. Depth camera: RealSense, OAK-D, Orbbec.
# GPS (NMEA), IMU filters and RViz plugin, Dynamixel servos, joystick test (jstest), lsusb.
RUN apt-get update && apt-get install -y --no-install-recommends \
      ros-jazzy-rplidar-ros ros-jazzy-urg-node \
      ros-jazzy-realsense2-camera ros-jazzy-realsense2-description ros-jazzy-depthai-ros ros-jazzy-orbbec-camera \
      ros-jazzy-nmea-navsat-driver ros-jazzy-imu-tools ros-jazzy-dynamixel-sdk \
      usbutils joystick python3-pip \
    && rm -rf /var/lib/apt/lists/*

# Web browser for the desktop. Ubuntu's own firefox package is a snap, which cannot run in a container,
# so Firefox comes from Mozilla's apt repository (Intel/AMD and ARM).
RUN apt-get update && apt-get install -y --no-install-recommends curl ca-certificates \
    && install -d -m 0755 /etc/apt/keyrings \
    && curl -fsSL https://packages.mozilla.org/apt/repo-signing-key.gpg -o /etc/apt/keyrings/packages.mozilla.org.asc \
    && echo 'deb [signed-by=/etc/apt/keyrings/packages.mozilla.org.asc] https://packages.mozilla.org/apt mozilla main' > /etc/apt/sources.list.d/mozilla.list \
    && printf 'Package: *\nPin: origin packages.mozilla.org\nPin-Priority: 1000\n' > /etc/apt/preferences.d/mozilla \
    && apt-get update && apt-get install -y --no-install-recommends firefox \
    && rm -rf /var/lib/apt/lists/*

# Text in any language: UTF-8 locale, fonts for most scripts (Latin, Cyrillic, Arabic, Devanagari,
# Chinese, Japanese, Korean, emoji), time zones (TZ in .env).
RUN apt-get update && DEBIAN_FRONTEND=noninteractive apt-get install -y --no-install-recommends \
      locales tzdata fonts-noto-core fonts-noto-cjk fonts-noto-color-emoji \
    && locale-gen en_US.UTF-8 \
    && rm -rf /var/lib/apt/lists/*
ENV LANG=en_US.UTF-8

# dialout/video: serial ports and USB cameras without sudo.
# sudo asks no password, so students can apt install. Where a password is asked (su, login): ubuntu.
RUN usermod -aG dialout,video ubuntu && mkdir -p /home/ubuntu/ros2_ws/src && chown -R ubuntu:ubuntu /home/ubuntu/ros2_ws \
    && echo 'ubuntu ALL=(ALL) NOPASSWD:ALL' > /etc/sudoers.d/ubuntu \
    && echo 'ubuntu:ubuntu' | chpasswd \
    && echo 'source /opt/ros/jazzy/setup.bash; if [ -f /home/ubuntu/ros2_ws/install/setup.bash ]; then source /home/ubuntu/ros2_ws/install/setup.bash; fi' >> /etc/bash.bashrc

COPY --chmod=755 start-desktop.sh lab lab-webcam /usr/local/bin/
# A Windows checkout may give the scripts CRLF line endings, which break the shebang.
RUN sed -i 's/\r$//' /usr/local/bin/start-desktop.sh /usr/local/bin/lab /usr/local/bin/lab-webcam

# Ease of use: http://localhost:6080 goes straight to the desktop, a terminal opens with it,
# and every terminal starts with a short list of commands.
COPY lab-help.txt /etc/lab-help.txt
# Copy and paste between the browser desktop and this computer without noVNC's clipboard panel.
COPY clipboard.js /usr/share/novnc/clipboard.js
RUN sed -i 's#</head>#<script type="module" src="clipboard.js"></script></head>#' /usr/share/novnc/vnc.html \
    && grep -q clipboard.js /usr/share/novnc/vnc.html
RUN echo '<meta http-equiv="refresh" content="0;url=vnc.html?autoconnect=1&resize=remote">' > /usr/share/novnc/index.html \
    && printf '[Desktop Entry]\nType=Application\nName=Terminal\nExec=xfce4-terminal --working-directory=/home/ubuntu/ros2_ws\n' > /etc/xdg/autostart/lab-terminal.desktop \
    && echo 'cat /etc/lab-help.txt' >> /etc/bash.bashrc \
    && touch /home/ubuntu/.sudo_as_admin_successful   # hides Ubuntu's sudo hint in every new terminal

# Persistence (see the volumes in compose.yaml): /home/ubuntu is a volume, and packages added with
# apt are recorded by the 99lab-packages hook and installed again by `lab restore` in a new container.
# Keep this after the last apt-get install: the baseline is what the image itself contains.
COPY 99lab-packages /etc/apt/apt.conf.d/99lab-packages
RUN rm -f /etc/apt/apt.conf.d/docker-clean \
    && apt-mark showmanual | LC_ALL=C sort > /etc/lab-apt-baseline
# pip installs into ~/.local (persistent); Ubuntu otherwise refuses pip outside a virtualenv.
ENV PIP_BREAK_SYSTEM_PACKAGES=1

USER ubuntu
WORKDIR /home/ubuntu/ros2_ws
# GUI programs started from `docker compose exec` open on the browser desktop.
ENV DISPLAY=:20
CMD ["start-desktop.sh"]
