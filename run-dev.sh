#!/bin/bash

set -x

xhost +local:docker

USER_UID=$(id -u)

docker run -d -e DISPLAY=$DISPLAY \
    -v /tmp/.X11-unix:/tmp/.X11-unix \
    -v=/run/user/${USER_UID}/pulse:/run/user/1000/pulse \
    -v $(pwd):/app/workspace \
    gui_python:v2 bash

xhost -local:docker
