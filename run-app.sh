#!/bin/bash
# Lanza Mr Beat directamente: ventana en el X11 del host, audio por Pulse/PipeWire.
set -e
xhost +local:docker

USER_UID=$(id -u)

docker run -it --rm \
    -e DISPLAY=$DISPLAY \
    -v /tmp/.X11-unix:/tmp/.X11-unix \
    -v=/run/user/${USER_UID}/pulse:/run/user/1000/pulse \
    -v $(pwd):/app/workspace \
    gui_python:v2 python main.py

xhost -local:docker
