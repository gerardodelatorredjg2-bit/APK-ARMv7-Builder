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

El workflow incluye ClamAV y actualiza sus firmas antes del análisis. En las ejecuciones 8 y 9, `freshclam` y `clamscan` terminaron con código 0. En la ejecución 9, ClamAV informó **3.628.218 firmas conocidas**, **1.000,72 MiB de datos escaneados** y **cero archivos infectados detectados**. Esto significa que ClamAV no encontró amenazas con las firmas disponibles; no demuestra riesgo cero ni sustituye otras comprobaciones.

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


## Recuperación IL2CPP

La ejecución 7 de GitHub Actions completó Cpp2IL con código 0 y generó **109 ensamblados DLL** a partir de `libil2cpp.so` y `global-metadata.dat`. No generó archivos `.cs` en esa etapa.

**Corrección sobre Cpp2IL:** las ejecuciones 7–10 usaron un nightly de la rama `development` y seleccionaron `dll_il_recovery` cuando el formato aparecía disponible. La revisión del código fuente actual de esa rama muestra que `AsmResolverDllOutputFormatIlRecovery` llama a `MethodAnalysisContext.Analyze()` y a `IlGenerator.GenerateIl()` para intentar recuperar instrucciones CIL; también deja stubs en métodos sin análisis, métodos del framework y casos que fallan. Por tanto, la afirmación anterior de que toda la rama de desarrollo solo genera métodos vacíos estaba desactualizada y fue demasiado tajante. Referencia de código: https://github.com/SamboyCoding/Cpp2IL/blob/development/Cpp2IL.Core/OutputFormats/AsmResolverDllOutputFormatIlRecovery.cs.

Sin embargo, **no está demostrado todavía cuánto código real se recuperó en esta APK**: el workflow anterior guardaba `reports/cpp2il.log` solo en el runner y no imprimía el porcentaje que Cpp2IL calcula como `X% of methods successfully decompiled (X / Y)`. La cifra de 109 DLL y los archivos C# de ILSpy no sustituyen esa métrica ni la inspección de métodos del juego.

En la ejecución 10, ILSpy 10.1.1 volvió a fallar (código 70) en los cinco ensamblados principales que se habían marcado. La exportación de AssetRipper produjo **7.858 archivos**, incluidos **1.588 archivos serializados de Unity**, **523 archivos C#**, **716 texturas** y **335 archivos de audio**. A diferencia de lo que se creyó al principio, sí existe `ProjectSettings/ProjectVersion.txt` dentro de `ExportedProject`. AssetRipper identificó las versiones de Unity **6000.3.19f1** y **6000.3.30f1**, y exportó para **6000.3.30f1**. Esto confirma que hay una estructura de proyecto reconstruida, pero no que el proyecto original completo ni todos sus scripts estén recuperados.

Todos los ensamblados y archivos exportados permanecieron en el runner temporal. El workflow no publica artefactos con el APK, DLL, C# ni recursos.

## Estado de la compilación ARMv7

**No hay APK ARMv7 construida todavía.** La APK recibida contiene solo binarios nativos AArch64. Aunque la recuperación IL2CPP tenga éxito, habrá que comprobar si se pueden reconstruir las dependencias, los recursos y el proyecto Unity y si los componentes nativos cuentan con código fuente o versiones ARMv7 compatibles. No se deben renombrar bibliotecas ARM64 ni presentarlas como ARMv7.


## Próxima comprobación

La ejecución 11 confirmó que Cpp2IL legacy **2022.0.7 no es compatible con esta APK**: terminó con código 255 y el error explícito `Unsupported metadata version found! We support 24-29, got 39`. No generó DLL ni C# con esa versión. La ejecución 12 repite el análisis con el lector de cabecera IL2CPP añadido a `scripts/inspect_apk.py`; debe confirmar la versión 39 en el informe JSON. Esta prueba legacy se conserva solo como diagnóstico negativo y no como ruta de compilación. Los contadores `throw null;` y `NotImplementedException` son indicios, no una prueba completa de recuperación.
