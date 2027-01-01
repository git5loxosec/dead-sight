# DEAD SIGHT 274 · Residencia 02

El único mapa es Residencia 02. Servir dist en localhost o HTTPS. La raíz y los enlaces con map=1 o map=2 cargan el mismo nivel. Compartir copia la dirección principal del juego. La URL pública seguirá mostrando la versión desplegada hasta publicar estos cambios.

Se retiraron el selector, la primera vivienda, el patio y sus texturas y volúmenes de luz. Se mantiene la identidad de la app instalada. El servicio de caché reconoce el prefijo anterior para reutilizar los archivos verificados, descarta el modelo retirado y elimina la caché antigua al activar la nueva.

La exposición interpola la luz precalculada entre cuatro celdas, con respuesta más rápida al acercarse a una superficie iluminada y recuperación gradual en la oscuridad. Se ajustan el rebote cálido, las sombras de contacto, la apertura y potencia de la linterna y el realce de texturas en contornos de alto contraste. La óptica reduce la separación de canales en los bordes. La oscilación lateral sigue la velocidad transversal y el balanceo se amortigua en cada pisada. Las texturas fuente se mantienen. La linterna todavía puede filtrar luz en las esquinas y no proyecta sombras dinámicas.

## Evaluación

La búsqueda utiliza 40 capturas HDR en Chromium de cuatro vistas y diez acabados de materiales. Se evalúan 100.000 combinaciones únicas de lente, nitidez, sombras, altas luces, amortiguación, impacto del talón y acabado. Se toman 350 muestras por vista para estimar contraste y exposición. Cada combinación simula marcha, giro, frenada y apuntado a 30, 60, 90 y 120 Hz. Se comparan las dos mejores por cada bloque de mil con el filtro WebGL a 160 × 80 y las doce finalistas a 740 × 360. Se incluye la configuración de la revisión anterior como control sobre el motor nuevo. La columna de coste de cada fase solo se compara dentro de esa fase. La calidad perceptual y los FPS físicos no se deducen de este indicador.

## Reproducción

Usar Python con Playwright, Pillow y NumPy, Node y Chromium con SwiftShader en /tmp/chromium. La carpeta dist es autónoma. Las pruebas comparativas y la regeneración requieren ../r273 con su distribución y registros. Para regenerar ejecutar python build.py. Para repetir la búsqueda retirar iterations.csv, restaurar best.json de la revisión 273, ejecutar python build.py, python optimize.py 2 y bash finish.sh. Las pruebas adicionales son python menu.py 1, python sharetest.py, python verify_map.py y python compare.py.

Se seleccionó la variante 48981 en ambas resoluciones. Conserva el relieve del acabado 0. El paquete de ejecución baja de 29,8 a 21,8 MB. La prueba de migración verificó los 16 archivos sin conexión, la ausencia del modelo retirado y la apertura de los enlaces antiguos. El prefijo de caché histórico permanece en el servicio de actualización exclusivamente para localizar y retirar cachés anteriores.
