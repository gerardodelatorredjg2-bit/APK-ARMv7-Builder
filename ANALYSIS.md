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

## Artefactos del análisis

El workflow antiguo llegó a publicar `apk-analysis` (APK original y archivos de descompilación) y `armv7-feasibility`. En la ejecución 7 se añadió una limpieza automática y se comprobó que el repositorio quedó con **cero artefactos de Actions**. El workflow actual ya no sube APK, código fuente recuperado ni archivos extraídos.


## Identidad y procedencia detectadas

- Package ID: `com.PanikArcade.CloverPit`
- Firma APK: APK Signature Scheme v2 y v3 verificadas.
- Nombre del certificado firmante: `CN=APKVISION.ORG`.
- SHA-256 del certificado: `a54b28d5675941c1d39d6937b4f8e4c69966dede417aca2785bd8dc840c8d1d8`.

La validez criptográfica de la firma solo confirma que el paquete no cambió después de ser firmado con esa clave. No demuestra que el archivo proceda del desarrollador original ni que sea inocuo. El nombre del certificado no coincide con el estudio que desarrolla CloverPit.

El FAQ del desarrollador identifica Google Play y Apple App Store como las plataformas móviles oficiales y advierte que las versiones de otras plataformas pueden ser clones o estafas. Por seguridad, no se debe instalar ni volver a firmar esta copia de terceros como si fuera una compilación oficial.

## Seguridad antivirus

Se añadió un paso de ClamAV al workflow para actualizar definiciones y escanear el APK sin ejecutarlo. El resultado debe consultarse en el artefacto `armv7-feasibility` de la última ejecución; no se debe afirmar que el archivo está limpio sin un escaneo completado y con firmas actualizadas. Un resultado limpio de ClamAV tampoco garantiza riesgo cero.

## Qué hace falta para continuar

Para generar ARMv7 real, el titular del proyecto debe proporcionar un proyecto Unity fuente o una compilación oficial ARMv7 con todos los plugins nativos equivalentes. Esta APK solo contiene bibliotecas AArch64; no se debe fabricar una carpeta `armeabi-v7a` con archivos renombrados.


## Resultado final del control antivirus (19-12-2026)

La última ejecución de ClamAV **no da un veredicto limpio**:
- `freshclam` terminó con error 2 porque no pudo bloquear su archivo de registro (`/var/log/clamav/freshclam.log`).
- `clamscan` terminó con código 0, pero el archivo de salida quedó vacío y no se verificó que hubiese una base de firmas actualizada.
- Por lo tanto, el resultado es **inconcluso**. No se debe instalar ni distribuir esta APK basándose en ese escaneo.

## Ruta oficial de CloverPit

El FAQ de Panik Arcade indica que CloverPit está publicado en PC, Xbox/Game Pass y móvil por Google Play / Apple App Store; las versiones en plataformas no mencionadas son clones. La APK analizada lleva una firma de `APKVISION.ORG`, que no acredita procedencia oficial.

- Sitio/FAQ oficial: https://www.panikarcade.games/cloverpit
- Google Play oficial: https://play.google.com/store/apps/details?id=com.PanikArcade.CloverPit
- Contacto del estudio: hello@panikarcade.games

## Límites de una reconstrucción

No se ha creado una versión ARMv7 ni se ha convertido esta copia en un producto oficial. Un port íntegro a otro motor exigiría reimplementar el juego y disponer de derechos/licencia para reutilizar su código, arte, audio, textos y demás recursos. La opción técnica de Unity es compilar desde el proyecto original con ARMv7 habilitado; el binario ARM64 extraído no sustituye ese proyecto.


## Recuperación IL2CPP en curso

El workflow actualizado incorpora una prueba con Cpp2IL para intentar reconstruir ensamblados administrados a partir de `libil2cpp.so` y los metadatos Unity. La salida se conserva únicamente en el runner temporal y no se publica como artefacto. El resultado de esta prueba debe confirmarse en la ejecución 7; todavía no equivale a un proyecto Unity fuente ni a una compilación ARMv7.

## Estado de la compilación ARMv7

**No hay APK ARMv7 construida todavía.** La APK recibida contiene solo binarios nativos AArch64. Aunque la recuperación IL2CPP tenga éxito, habrá que comprobar si se pueden reconstruir las dependencias, los recursos y el proyecto Unity y si los componentes nativos cuentan con código fuente o versiones ARMv7 compatibles. No se deben renombrar bibliotecas ARM64 ni presentarlas como ARMv7.
