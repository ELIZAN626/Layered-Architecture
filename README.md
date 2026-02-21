# Piano Tiles
<img src="screenshots/sc1.png" width=300>  <img src="screenshots/sc2.png" width=300>

juego de piano tiles from scratch

## Requirements
* python
* pygame

## Teammates

Elí
Dario
Fabricio
David Vela
Diego

# Piano Tiles - Arquitectura por Capas

Este proyecto ha sido desarrollado siguiendo una Arquitectura de Niveles, separando las responsabilidades de datos, logica y visualizacion para facilitar el mantenimiento y la escalabilidad.

---

## Integracion de Capas (Arquitectura del Proyecto)

El codigo se organiza en tres niveles principales coordinados desde un punto central, permitiendo que cada componente funcione de manera independiente:

### Capa de Datos (src/data)
* Clase principal: AssetManager.
* Responsabilidad: Gestion de recursos externos (imagenes y sonidos).
* Funcion: Centraliza la carga de archivos para que el resto del sistema no tenga que gestionar rutas de directorios o carga de memoria directamente.

### Capa de Logica (src/logic)
* Clase principal: GameEngine.
* Responsabilidad: El cerebro del juego.
* Funcion: Gestiona el estado de las fichas, la puntuacion, la velocidad y la deteccion de clics. Procesa datos puros sin conocimiento de la interfaz grafica.

### Capa de UI / Presentacion (src/ui)
* Clase principal: GameRenderer.
* Responsabilidad: Visualizacion y renderizado.
* Funcion: Toma el estado actual de la logica y los recursos de la capa de datos para dibujarlos en la ventana de Pygame.

### Integrador (src/main.py)
Es el punto de entrada que orquesta la interaccion. Crea las instancias de cada capa y maneja el Game Loop, actuando como puente para pasar informacion de una capa a otra (por ejemplo, enviando eventos de mouse a la logica).

---

## Como Ejecutar el Juego


### 1. Requisitos previos
Asegurarnos de tener instalado Python y la libreria Pygame.

```bash
pip install pygame

### 2. Ejecutar el juego

python src/main.py