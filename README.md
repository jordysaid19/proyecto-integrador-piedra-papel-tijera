# Proyecto Integrador: Juego Interactivo "Piedra, Papel o Tijera"

* **Estudiante:** Jordy Said Juiña Espinosa
* **Docente:** Ing. Liliam Aman
* **Asignatura:** Lógica de Programación (Universidad Internacional del Ecuador - UIDE)

## Objetivo del Sistema
Desarrollar un sistema interactivo en Python que permita simular partidas de "Piedra, Papel o Tijera" contra la computadora, integrando los conocimientos de diseño lógico, estructuras condicionales, ciclos repetitivos y programación modular adquiridos a lo largo de las cuatro unidades de la asignatura.

## Descripción de Funcionalidades
* **Interfaz de Consola y Validación (`iniciar_juego`):** Captura las jugadas del usuario limpiando mayúsculas y espacios (`.lower().strip()`) para evitar errores de ejecución.
* **Generación Aleatoria del Rival (`generar_jugada_pc`):** Utiliza el módulo `random` para que la computadora elija una jugada imparcial en cada turno.
* **Motor de Reglas (`determinar_ganador`):** Evalúa victorias, derrotas y empates aplicando estructuras `if/elif/else` y conectores lógicos (`and`, `or`).
* **Control de Rondas y Resumen Estadístico (`mostrar_resumen`):** Mantiene activo el juego mediante un ciclo `while` y, al finalizar, calcula el marcador global y el porcentaje de efectividad del jugador.

## Archivos del Repositorio
* `proyecto_final_ppt.py`: Código fuente completo y modularizado (Unidades 1 a 4).
* `Diagrama_de_flujo.jpg`: Diagrama funcional de flujo del sistema.
* `Diagrama_arquitectura.png`: Diagrama de arquitectura modular en capas.
