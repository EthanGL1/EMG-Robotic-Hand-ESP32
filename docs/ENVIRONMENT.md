# Entorno y dependencias

## Firmware

Arduino CLI y la plataforma Espressif `esp32:esp32` se usan para compilar los sketches. Los dos controladores del Modo 3 dependen de la biblioteca ESP32Servo. `firmware/compile_all.ps1` compila los cinco sketches activos; no programa una placa y no confirma la revisión física del módulo.

## Python

Las dependencias se separan por función:

- `software/requirements/mode1.txt`: OWO 3.2.0 y adquisición D3/V3.
- `software/requirements/research-analysis.txt`: protocolos auxiliares, análisis de señal y modelo exploratorio.

Usa un entorno virtual distinto para cada archivo de dependencias. Las instrucciones de Windows están en [guía de uso](USER_GUIDE.md). Los scripts seleccionan puertos seriales durante la ejecución y no fijan el COM del equipo de una sola persona.

## Salidas y hardware

Las rutas comunes se definen en `software/project_paths.py`. Los CSV y resultados de análisis permanecen locales y se ignoran por Git. Cierra el monitor serial antes de iniciar una aplicación que use el puerto.
