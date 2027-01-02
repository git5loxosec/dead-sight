# DEAD SIGHT 271 · Residencia 02

Versión local. Servir dist por HTTP en localhost y abrir /?map=2. La revisión publicada sigue siendo la 270.

El acabado de las superficies usa los mapas existentes. La selección reduce la intensidad de las normales en yeso y otros materiales para contener brillos y relieve excesivo. Se combina oclusión del suelo y zócalos con un rebote cálido dependiente de la iluminación precalculada. La lente separa menos los canales en la periferia. El balanceo se retrasa según la marcha y se amortigua al apuntar. La linterna aún puede filtrar luz en esquinas.

## Evaluación local

Se procesaron 40 capturas HDR a 160 × 80 de Chromium con diez acabados de material y cuatro vistas. Cada una de las 1000 variantes procesa cuatro imágenes de su acabado con el shader de pantalla y simula marcha, giro, frenada y apuntado a 30, 60, 90 y 120 Hz. La tabla iterations.csv recoge óptica, detalle de textura, sombras, altas luces, amortiguación, impacto del talón y acabado. La iluminación indirecta y oclusión geométrica quedan fijas durante la búsqueda. La puntuación combina exposición, contraste, movimiento y respuesta de cámara. La primera fila es una referencia experimental de la 271. La variante 979 minimiza el coste. El resultado no mide realismo percibido ni FPS de Android.

## Reproducción

Conservar ../r270/dist, ../r270/test.log y ../r270/best.json junto a esta carpeta. Usar Python, Playwright, Chromium en /tmp/chromium y Node. Ejecutar python build.py para regenerar la revisión. Para repetir la búsqueda retirar best.json, ejecutar python build.py, python optimize.py 2 y python build.py. Ejecutar python test.py 2 >test.log, python migration.py >migration.log, python hud.py 2 >hud.log, node check.cjs >sim.log y python audit.py.
