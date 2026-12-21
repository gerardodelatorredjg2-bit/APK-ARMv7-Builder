# Horsey Android — prototipo inicial

Este proyecto crea una aplicación Android de prueba con el mapa de De Horsey Island y controles táctiles básicos. **No es una conversión completa del juego Horsey Game**: el ejecutable disponible es un binario Windows x86-64 y no se dispone del código fuente original. Este prototipo no reproduce la lógica, simulación, personajes ni progresión del juego.

## Objetivos técnicos

- Android 7.1 o posterior: `minSdk 25`.
- Interfaz horizontal con controles táctiles de prueba.
- El mapa se empaqueta localmente; la app no requiere conexión a Internet.
- Esta primera app usa WebView y no incluye bibliotecas nativas propias.

## Crear APK

En GitHub Actions, ejecuta **Build Horsey Android prototype**. El flujo compila `app-debug.apk` y publica el artefacto `horsey-android-prototype` durante 14 días. La APK debug es para pruebas/sideload; no es una publicación firmada para una tienda.

## Siguiente etapa

Reimplementar la lógica del juego en un motor multiplataforma o recuperar el proyecto original. El prototipo actual únicamente comprueba la base Android, el escalado y el movimiento táctil en el mapa.
