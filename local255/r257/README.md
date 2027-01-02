# DEAD SIGHT · 257

Versión local. dist contiene la aplicación estática. La prueba de navegador usó el HTML autónomo generado desde la misma revisión.

## Materiales CC0
- [Kloppenheim 06](https://polyhaven.com/a/kloppenheim_06) para los reflejos del equipo y la iluminación hemisférica. Se reduce el rango de los picos antes del filtrado. Hay un entorno LDR de reserva.
- [Ground 037](https://ambientcg.com/view?id=Ground037) aporta fotogrametría, color, normales, oclusión, rugosidad y altura. El relieve visual se limita a 22 mm. Las colisiones conservan el plano original.
- [Metal 032](https://ambientcg.com/view?id=Metal032), [Brown Leather](https://polyhaven.com/a/brown_leather) y [Denim Fabric 03](https://polyhaven.com/a/denim_fabric_03) aportan microdetalle lineal comprimido. Se conserva la pintura original del fusil y del uniforme.
- El follaje y los cascotes son geometría procedural del juego. Las piernas usan los clips Mixamo ya integrados en 256. No se grabó una sesión nueva.

## Desarrollo
Desde r257, conservar ../r256 como entrada. Para regenerar el HTML de la versión anterior se necesita ../r256/DEAD-SIGHT-0.5.html. Comprobar los originales con `sha256sum -c source.sha256`. Ejecutar `OPENBLAS_NUM_THREADS=1 python bake257.py`, `python upgrade.py`, `python verify.py`, `node motion.cjs`. Se usan Python, SciPy, NumPy, ImageMagick y Node. El cálculo previo evita repetir optimizaciones en cada dispositivo.
 
steps.csv contiene mil pasos por objetivo. Las pérdidas miden la aproximación de radiancia, altura y cuantización, las distancias de distribución espacial y el error de postura con penalización por aceleración. Cada pérdida se compara dentro de su propio grupo. No mide percepción humana.

## Pruebas
Con Playwright y Chromium en /tmp/chromium, ejecutar `python bench.py 256` y `python bench.py 257`. Los resultados se guardaron en base.log y final.log. El nombre interno portrait del último caso corresponde a una prueba de disparo y recarga en calidad alta. La medición usa SwiftShader con entrada táctil emulada a 512 × 288. Tres muestras con lectura sincronizada son una comprobación preliminar y no predicen FPS ni temperatura en Android. En el patio se pasó de 81 a 82 texturas. Se reduce la malla de terreno en dispositivos táctiles y en modo económico.

## Instalación y actualizaciones
Se puede instalar desde el menú principal en navegadores compatibles. El manifiesto solicita pantalla completa en horizontal. El navegador y el sistema operativo pueden conservar controles del sistema. La instalación inicial requiere conexión. Al abrir la aplicación, volver desde segundo plano, recuperar conexión o cada 15 minutos en primer plano se comprueban las actualizaciones. Cuando una partida está activa, la nueva versión se aplica al regresar al menú principal.

Para cada publicación, desde esta carpeta ejecutar `node pwa.cjs` después de generar dist. El script genera sw.js con las huellas de los archivos. Publicar el contenido de dist junto con .nojekyll en gh-pages. El trabajador solo sustituye la caché cuando todos los archivos coinciden. La prueba pwa_test.py usa Chromium sin WebGL para aislar la descarga y el acceso sin conexión.
