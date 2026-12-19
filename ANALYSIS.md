# Resultado del análisis de la APK recibida

**Estado:** APK descargada y descompilada con Apktool. El workflow de GitHub Actions finalizó correctamente.

- Archivo: `original.apk`
- Tamaño: 208,719,755 bytes (aprox. 199 MiB)
- Entradas ZIP: 176
- DEX encontrado: `classes.dex`
- Resultado de ABI: solo se encontró `arm64-v8a`
- Bibliotecas ARMv7 (`armeabi-v7a`): ninguna

## Bibliotecas nativas encontradas

Todas están dentro de `lib/arm64-v8a/`:

- `libAPKVISION.so` — ELF AArch64 de 64 bits
- `lib_burst_generated.so` — ELF AArch64 de 64 bits
- `libc++_shared.so` — ELF AArch64 de 64 bits
- `libil2cpp.so` — ELF AArch64 de 64 bits
- `libil2cpp.usym.so` — archivo auxiliar, no es una biblioteca ELF
- `libmain.so` — ELF AArch64 de 64 bits
- `libstub.so` — ELF AArch64 de 64 bits
- `libswappywrapper.so` — ELF AArch64 de 64 bits
- `libunity.so` — ELF AArch64 de 64 bits

## Conclusión ARMv7

Esta APK no incluye una compilación ARMv7. El conjunto de bibliotecas Unity/IL2CPP está compilado para ARM64. No es válido copiar esas bibliotecas a `lib/armeabi-v7a/`, renombrarlas ni cambiar solo el Manifest: seguirían siendo código máquina AArch64 y no cargarían en un proceso ARM de 32 bits.

Para producir una versión ARMv7 real se necesita el proyecto fuente de Unity y sus plugins nativos, o una compilación ARMv7 legítima de cada biblioteca nativa usada por esta aplicación. Con solo esta APK no se puede reconstruir con fiabilidad el código nativo de 32 bits.

## Descompilación

- Apktool: completó la decodificación de recursos, Manifest y Smali.
- JADX: se ejecutó, pero terminó con errores. El registro está incluido en el artefacto de Actions.
- El núcleo nativo IL2CPP permanece en `libil2cpp.so`; descompilar el DEX no lo convierte en código fuente C# original.

## Artefacto

La ejecución de GitHub Actions publicó el artefacto `apk-analysis`, que contiene la APK original, el árbol de Apktool, los registros y los informes. Está disponible en la ejecución de Actions hasta el 26 de diciembre de 2026.
