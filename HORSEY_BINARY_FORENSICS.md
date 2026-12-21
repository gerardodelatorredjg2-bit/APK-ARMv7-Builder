# Horsey Game — análisis estático del ejecutable

## Alcance y seguridad

Se examinó el contenido del archivo RAR de forma estática. No se ejecutó `Horsey.exe`, no se cargó `steam_api64.dll` y no se publicó el paquete original ni los recursos en este repositorio.

## Hallazgos verificables

- El archivo RAR contiene 452 entradas.
- Se extrajeron localmente 440 archivos o entradas de la carpeta del juego para su inspección; el contenido de datos y sonido suma aproximadamente 57,2 MB.
- `Horsey.exe` es PE32+ / Windows x86-64, subsistema Windows GUI, tamaño 3.413.504 bytes.
- El directorio de datos PE `CLR Runtime Header` está vacío. No es un ensamblado .NET administrado: herramientas como ILSpy o dnSpy no pueden reconstruirlo como código C#.
- La tabla de importación incluye APIs de Windows, `OPENGL32.dll`, `steam_api64.dll`, `WINMM.dll` y otras bibliotecas del sistema.
- El binario contiene cadenas de diagnóstico de SDL 2.30.9 y referencias a OpenGL. Esto es consistente con un juego nativo para Windows, no con un proyecto Unity/XNA administrado.
- No se encontró una firma de depuración CodeView `RSDS` ni una ruta PDB incrustada al buscar en el ejecutable. No hay símbolos de depuración útiles evidentes.
- La carpeta `_CommonRedist` incluye un instalador XNA Framework, pero eso por sí solo no demuestra que el ejecutable use XNA. El encabezado PE indica que el ejecutable es nativo y no .NET.
- Los datos del juego incluyen recursos de spritesheets y sus atlas XML, sonidos WAV/OGG, datos XML y un mapa Tiled TMX de 400 × 225 celdas con tiles de 32 × 32. Estos recursos no contienen la lógica de simulación.

## Recuento de archivos dentro de la carpeta del juego

- 359 WAV
- 22 OGG
- 23 PNG
- 9 XML
- 6 CRF
- 2 JPG
- Otros archivos de configuración, datos, fuentes, mapa y binarios

## Identidad del paquete recibido

El archivo contiene `Read_Me_Instructions.txt` con instrucciones y marca de SteamRIP, además de archivos de configuración de un emulador de Steam. El `steam_appid.txt` incluido indica App ID `3602570`. La ficha oficial de Steam identifica el App ID como **Horsey Game**, desarrollado y publicado por **Captain Games**, con lanzamiento el 18 de febrero de 2026 y sistemas indicados Windows y macOS.

La presencia de un paquete SteamRIP no demuestra por sí sola quién es el titular de los derechos. Tampoco acredita que el ejecutable sea una compilación de desarrollo original. Por esta razón, los binarios y recursos se mantuvieron fuera del repositorio público.

## Qué podría producir la descompilación

Un descompilador nativo como Ghidra puede intentar generar pseudocódigo C aproximado y un grafo de funciones desde el binario x86-64. Sin símbolos ni PDB, los nombres, tipos y estructura de clases pueden quedar incompletos. El resultado no es el código fuente original ni un proyecto que pueda compilarse directamente para Android.

## Conclusión para Android

No se puede generar una APK ARMv7 funcional a partir de este EXE mediante una conversión automática. Haría falta:

1. Código fuente C/C++ original o un proyecto reconstruido/reimplementado.
2. Reemplazar o portar las llamadas específicas de Windows.
3. Portar gráficos, audio, almacenamiento, integración de plataforma y entrada.
4. Compilar todas las dependencias nativas para Android `armeabi-v7a` (y, para más cobertura de dispositivos, valorar también `arm64-v8a`).
5. Implementar controles táctiles y validar el juego en dispositivos reales.

Los recursos inspeccionados pueden servir como referencia técnica para entender la estructura general del juego, pero no restituyen la lógica compilada.
