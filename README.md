# Mr Beat (Kivy en Docker)

Drum machine en Kivy + audiostream, corriendo en un contenedor con salida de
video al servidor X11 del host y audio vía el socket de PulseAudio/PipeWire.

## Chuleta: cómo hacer lo que hay que hacer

| Quiero... | Comando (desde la raíz del proyecto) |
|---|---|
| Ver la app corriendo (ventana + audio) | `./run-app.sh` |
| Entrar a un bash del contenedor | `./run-dev.sh` (adentro: `python main.py`) |
| Reconstruir la imagen (si no existe o la borré) | `docker build -t gui_python:v2 .` |
| Ver si la imagen existe | `docker images \| grep gui_python` |
| Apagar la app desde terminal | `docker stop mrbeat` |
| Backup offline de la imagen | `docker save gui_python:v2 \| gzip > gui_python_v2.tar.gz` |
| Restaurar ese backup | `docker load < gui_python_v2.tar.gz` |
| Guardar mis cambios en el proyecto | `git add -A && git commit -m "..." && git push` |

Al cerrar la ventana, el contenedor se elimina solo (`--rm`).

## La regla de oro (por qué se perdió esto en 2025)

- **La imagen NO es eterna.** Un `docker image prune` o un cambio de disco
  se la lleva sin aviso.
- **El Dockerfile SÍ es eterno, pero solo si está comiteado y pusheado.**
  Después de tocar `Dockerfile`, `audiostream/` o cualquier archivo del
  proyecto:

  ```
  git add -A && git commit -m "qué cambié" && git push
  ```

- Todo lo que se instala "a mano" dentro del contenedor y no queda en el
  Dockerfile se pierde para siempre. Si necesitas algo nuevo, va al
  Dockerfile y se reconstruye.

## Primera vez (o después de perder la imagen)

```
docker build -t gui_python:v2 .
./run-app.sh
```

Eso es todo: el build compila audiostream adentro (la copia modificada de
este repo) e instala kivy 2.2.0 + cython 0.29.24.

## Si modificas `audiostream/` sin reconstruir la imagen

Instalar la versión nueva solo dentro del contenedor actual (lo que se
hacía en 2025):

```
./run-dev.sh
# dentro del contenedor:
cd /app/workspace/audiostream && python setup.py install && cd .. && python main.py
```

Si el cambio te sirve, hazlo permanente: commit, y la próxima
reconstrucción lo incluye solo.

## Cómo funciona

- `Dockerfile`: base `python:3.9-slim-bookworm` (pineada: en trixie ya no
  existen `libgl1-mesa-glx` ni las SDL 1.2), X11 + SDL1.2/SDL_mixer para el
  audio de audiostream, kivy 2.2.0, cython 0.29.24, y la copia modificada de
  `audiostream/` compilada dentro de la imagen.
- `pulse-client.conf`: hace que el contenedor use el servidor de audio del
  host por el socket montado (`/run/user/1000/pulse`).
- `run-*.sh`: `xhost +local:docker` (permiso para dibujar en tu X) + mounts
  de X11 y Pulse. uid 1000 == tu usuario, por eso el `pulse-client.conf`
  apunta a `/run/user/1000/pulse/native`.

## Troubleshooting

**No aparece la ventana**
- ¿Corriste `run-app.sh` (hace `xhost +local:docker`)? Sin eso, X rechaza
  al contenedor.
- ¿Tienes sesión gráfica? (`echo $DISPLAY` debe decir algo como `:0`).

**No hay sonido**
- Verifica que el socket exista: `ls /run/user/$(id -u)/pulse/native`.
  En Fedora moderno lo crea PipeWire.
- Adentro del contenedor: `pactl info` debe responder con el server del
  host.

**El build falla con paquetes que no existen**
- No subas la base de `bookworm` a `trixie` ni muevas de versión de
  Debian: los paquetes SDL 1.2 y Mesa viejos ya no están ahí. La base
  pineada es a propósito.

## Historia (para no repetirla)

En 2025 esto corría en una imagen local `gui_python:v2` construida a mano
por iteración en `~/playground/dock_mrbeat/` y `~/playground/expermient_892/`.
El error fue creer que *las imágenes de Docker son eternas*: la imagen se
perdió con un prune, el Dockerfile nunca se comiteó, y el proyecto quedó
varado. En 2026 se reconstruyó desde los experimentos del playground; la
receta ahora vive en este repo.
