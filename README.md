# Kivy en Docker

Para correr el contenedor hay que ejecutar `./run-devsh`
Está configurado para correr alguna de las imagenes preparadas con los requisitos básicos para Kivy y audiostream.

## gui_python:v2 bash

Esta versión de la imagen genera todo el entorno funcional para trabajar. Ya tiene todo instalado excepto por audiostream. 

En la carpeta de trabajo actual tengo la versión modificada de audiostream para poder ejecutarse como corresponde. Pero si tengo que iniciar nuevamente el contenedor tendré que instalarlo posicionandome en la carpeta y escribiendo: `python setup.py install`.

---

Por ahora estoy trabajando en hacer lo posible por compartirlo de manera uniforme a cualquier plataforma mediante Docker.