# Horsey Game — estado del port Android

## Estado actual

**No se ha generado una APK.** El archivo recibido no contiene un proyecto fuente que pueda compilarse para Android.

La inspección del archivo `HorseyGame.rar` encontró 452 entradas. Entre los archivos principales están:

- `Horsey Game/Horsey.exe` (3.413.504 bytes): ejecutable PE32+ para Windows, arquitectura x86-64, subsistema Windows GUI.
- `Horsey Game/steam_api64.dll` (7.342.504 bytes): DLL de Windows x86-64.
- Recursos del juego: imágenes, audio WAV/OGG, XML y el mapa `data/horsey.tmx`.
- Instaladores de dependencias de Windows en `_CommonRedist`.

No se encontraron proyectos ni fuentes con extensiones típicas como `.sln`, `.csproj`, `.cs`, `.cpp`, `.h`, `.vcxproj`, `.cmake`, `.gradle`, `.unity`, `.uproject`, `.godot`, `.java` o `.kt`. El encabezado PE tampoco declara un CLR Runtime Header.

## Por qué no se puede convertir directamente

Un ejecutable Windows x86-64 y una DLL Windows x86-64 no se convierten en código ARMv7 cambiando el nombre, empaquetándolos o modificando el manifiesto. Android necesita una aplicación adaptada a su runtime y, para ARMv7, código nativo compilado realmente para `armeabi-v7a`.

Los recursos de arte y sonido no contienen por sí solos la lógica del juego. Un port real requiere el proyecto fuente original y sus dependencias, o una reimplementación autorizada de la lógica y del sistema de renderizado/entrada.

## Objetivo de compilación solicitado

Cuando se aporte el proyecto fuente compatible, la configuración objetivo será:

- Android mínimo: API 25 (Android 7.1).
- ABI: `armeabi-v7a` (ARM de 32 bits).
- Controles táctiles: adaptar las acciones del juego a controles en pantalla y a eventos multitáctiles.
- Pruebas: instalación, inicio, audio, guardado, escalado de pantalla y controles en dispositivos ARMv7 reales.

La compatibilidad en todos los teléfonos no se puede garantizar: un dispositivo moderno que solo admita aplicaciones de 64 bits no podrá ejecutar una APK exclusivamente ARMv7. Una publicación más amplia normalmente necesitaría también una variante `arm64-v8a`, si las dependencias y el proyecto lo permiten.

## Lo que falta para continuar

1. Proyecto fuente original completo (código, assets fuente, archivos de proyecto y scripts de compilación).
2. Versiones y fuentes de las bibliotecas/motor utilizados, incluidas las dependencias de audio, gráficos e integración de Steam.
3. Confirmación técnica de que las dependencias pueden compilarse para Android ARMv7, o versiones Android/ARMv7 oficiales de esas dependencias.
4. Revisión de licencias y eliminación o sustitución de integraciones exclusivas de Windows/Steam que no correspondan en Android.

## Protección del repositorio

Esta rama parte de `main`; no modifica ni elimina archivos existentes. No se ha subido el RAR, el ejecutable, la DLL de Steam ni los recursos al repositorio público. El archivo incluye instrucciones de un paquete preinstalado de SteamRip, así que mantenerlo fuera del historial público evita publicar accidentalmente una distribución empaquetada de terceros.

## Próximo paso técnico

Aportar el proyecto fuente original. Con solo el ejecutable de Windows y sus recursos no es posible producir de forma honesta una APK funcional ARMv7 con controles táctiles.
