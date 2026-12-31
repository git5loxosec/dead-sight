# DEAD SIGHT · Residencia 01

Prueba de eliminación por equipos en primera persona con bots y controles táctiles. Gana tres rondas. Requiere WebGL 2.

Sirve la carpeta `dist` como contenido estático. El motor está en `game.js`, las dependencias en `vendor.js` y los modelos en tres archivos GLB. La demo funciona desde una subcarpeta.

## Producción de la revisión 254

Los archivos binarios finales ya están integrados. Para reproducir los cálculos desde el HTML original de la revisión 253 se usan Python 3, NumPy y SciPy. Ejecuta `python bake.py` y después `python build.py` en el directorio con ese HTML. La prueba de Chromium requiere Playwright y Chromium en /tmp/chromium. El empaquetado usa una captura del menú como fondo para navegadores sin WebGL.

El registro passes.csv contiene 200 pasos por proceso. Cada paso modifica la solución anterior. Los cinco procesos calculan las trayectorias de recarga, el ajuste de las mangas, la erosión del muro, el transporte de luz en la rejilla de la casa y el desgaste sobre los vértices del fusil.

Los créditos, enlaces de atribución y avisos de licencia se conservan en index.html. Los modelos SWAT de Mateusz Woliński y StG 44 de ELIZION están adaptados bajo CC BY 4.0. Los demás recursos conservan sus licencias de origen.
