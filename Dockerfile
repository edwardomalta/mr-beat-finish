# gui_python:v2 — reconstrucción del entorno original (julio 2025)
# Base python 3.9 + Debian bookworm pineados: coinciden con los
# __pycache__/*.cpython-39.pyc originales y con los paquetes de esa época.
# (NO subir a trixie: libgl1-mesa-glx y las SDL 1.2 ya no existen ahí)
FROM python:3.9-slim-bookworm

ENV DISPLAY=:0
ENV DEBIAN_FRONTEND=noninteractive

WORKDIR /app

# X11 + OpenGL: para dibujar la ventana en el servidor X del host
RUN apt-get update && apt-get install -y --no-install-recommends \
    libx11-6 libxext-dev libxrender-dev \
    libxinerama-dev libxi-dev libxrandr-dev \
    libxcursor-dev libxtst-dev \
    libmtdev1 libgl1-mesa-glx libgles2-mesa-dev \
    && rm -rf /var/lib/apt/lists/*

# SDL 1.2 + SDL_mixer: backend de audio que usa audiostream (setup.py sin USE_SDL2)
RUN apt-get update && apt-get install -y --no-install-recommends \
    libsdl1.2-dev libsdl-mixer1.2-dev \
    build-essential \
    pulseaudio-utils \
    && rm -rf /var/lib/apt/lists/*

# Audio: usar el servidor PulseAudio/PipeWire del host vía el socket montado
COPY pulse-client.conf /etc/pulse/client.conf

# Kivy (wheel) + Cython (para compilar audiostream)
RUN pip install --no-cache-dir kivy==2.2.0 cython==0.29.24

# La copia modificada de audiostream, horneada en la imagen.
# (Si la editas en el workspace, reinstala dentro del contenedor:
#   cd /app/workspace/audiostream && python setup.py install )
COPY audiostream/ /opt/audiostream/
RUN cd /opt/audiostream && rm -rf build && python setup.py install

WORKDIR /app/workspace
CMD ["bash"]
