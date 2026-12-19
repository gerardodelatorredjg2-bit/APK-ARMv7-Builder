# APK ARMv7 Builder

Proyecto para inspeccionar APKs Android, descompilar recursos y bytecode, y comprobar compatibilidad con ARMv7 (32 bits).

## Ejecutar el análisis

1. Abre la pestaña **Actions** del repositorio.
2. Selecciona **APK ARMv7 - descargar y analizar**.
3. Pulsa **Run workflow**. El enlace de la APK indicada está puesto como valor predeterminado.
4. Cuando termine, abre la ejecución y descarga el artefacto **apk-analysis**.

El artefacto contiene:
- APK original descargada.
- Proyecto decodificado con Apktool (manifest, recursos y Smali).
- Código Java aproximado generado por JADX.
- Informe de ABI y arquitectura ELF de las bibliotecas nativas.
- Salidas de `aapt`, `apksigner` y `zipalign`.

## Herramientas instaladas por el workflow

- Java 17
- Apktool
- JADX
- AAPT
- apksigner
- zipalign
- binutils / readelf
- Python 3 y utilidades ZIP

Las herramientas se instalan en el runner temporal de GitHub Actions cada vez que se ejecuta el workflow; no se instalan permanentemente en tu teléfono ni en GitHub.

## Importante sobre ARMv7

No es posible convertir una biblioteca nativa ARM64 (`arm64-v8a`) en ARMv7 (`armeabi-v7a`) cambiando el nombre de la carpeta o editando el Manifest. Para una aplicación con código nativo hacen falta bibliotecas `.so` compiladas realmente para ARMv7, o el código fuente para recompilarlas. Si la aplicación no contiene bibliotecas nativas, se debe revisar su código y dependencias antes de determinar si puede funcionar en un Android de 32 bits.

El análisis no modifica ni firma automáticamente la APK original. Primero identifica qué contiene y qué se puede adaptar con seguridad.

## Privacidad

La APK y los archivos descompilados se guardan como artefacto de la ejecución de Actions, no se añaden al historial Git del repositorio. En un repositorio público, cualquier persona con acceso de lectura al repositorio puede acceder a sus artefactos mientras estén disponibles; no ejecutes aquí APKs privadas o confidenciales.
