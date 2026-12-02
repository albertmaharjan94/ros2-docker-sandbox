#!/bin/bash
# Browser desktop: Xvnc (X server + VNC) -> XFCE -> noVNC web client on port 6080.
set -e
mkdir -p -m 1777 /tmp/.X11-unix
rm -f /tmp/.X20-lock /tmp/.X11-unix/X20   # stale locks left by a container restart
# compose.x11.yaml: make the host's own displays reachable too (DISPLAY=$HOST_DISPLAY).
[ -d /tmp/.hostX11 ] && ln -sf /tmp/.hostX11/X* /tmp/.X11-unix/

# Cameras and serial ports also under their usual names (/dev/video0, /dev/ttyUSB0), as OpenCV and
# most tutorials expect. Repeats every 2 s, so devices plugged in or removed later are followed.
sudo sh -c 'while :; do
  for d in /hostdev/video* /hostdev/ttyUSB* /hostdev/ttyACM*; do [ -e "$d" ] && ln -sf "$d" /dev/; done
  find /dev -maxdepth 1 -xtype l \( -name "video*" -o -name "ttyUSB*" -o -name "ttyACM*" \) -delete
  sleep 2
done' &

# New container: install again the apt packages the student added (list kept in the home volume).
lab restore > /tmp/lab-restore.log 2>&1 &

# Your own start commands (services, background nodes): put them in this file, it is kept.
[ -f ~/.lab-startup.sh ] && bash ~/.lab-startup.sh > /tmp/lab-startup.log 2>&1 &

# First start: build the workspace so `ros2 launch` works straight away.
# A build error in student code must not stop the desktop, hence `|| true`.
if [ ! -d /home/ubuntu/ros2_ws/install ]; then
  (source /opt/ros/jazzy/setup.bash && cd /home/ubuntu/ros2_ws && colcon build --symlink-install) || true
fi

# No VNC password: compose publishes 6080 and 5900 on 127.0.0.1 only, and compose.lan.yaml sets BIND_ADDR.
Xvnc "$DISPLAY" -geometry "${RESOLUTION:-1600x900}" -depth 24 -SecurityTypes None -AlwaysShared \
  -interface "${BIND_ADDR:-0.0.0.0}" &
until [ -S /tmp/.X11-unix/X20 ]; do sleep 0.2; done

dbus-launch startxfce4 &
exec websockify --web /usr/share/novnc "${BIND_ADDR:-0.0.0.0}:6080" localhost:5920
