# DEAD SIGHT 275 · Residencia 02

La carpeta dist funciona desde localhost o HTTPS. La selección de la calibración se hace solo en desarrollo. No se necesita ejecutar el optimizador ni cargar sus registros en el móvil.

## Cámara y luz

La medición de exposición combina la luz precalculada en la posición del personaje y en la dirección horizontal de la mirada. La distancia del haz limita la segunda muestra cuando la linterna está activa. La transición trabaja en pasos de exposición, con recuperación gradual en la oscuridad. La apertura del haz y la suavidad del borde responden a la proximidad de las superficies. Se ajustaron la oclusión y el rebote junto al suelo, con menos luz indirecta donde llega poca luz ambiente. La linterna todavía puede iluminar bordes detrás de una esquina y no genera un mapa de sombras dinámico.

La lente comparte la curva radial y el oscurecimiento periférico entre calidad normal y económica. La corrección de detalle limita el contraste añadido en función de la luminancia local. Se conserva el conjunto de texturas de la 274. El balanceo se atenúa en cuclillas y la inclinación recoge la velocidad del soporte de la cámara tras la pisada. El modo económico usa una lectura de textura en la pasada final.

## Método

Cada fila de iterations.csv prueba una combinación de nueve parámetros. Se muestrean cuatro vistas con 350 puntos cada una, usando 40 capturas HDR que cubren diez acabados de relieve y rugosidad. Se aplica una estimación de contraste, exposición, detalle y curvatura. La misma combinación pasa por marcha, giro, frenada y apuntado durante dos segundos a 30, 60, 90 y 120 Hz simulados. La puntuación considera también inclinación lateral, retraso y variación vertical. El filtro WebGL compara las dos mejores propuestas de cada lote de mil a 160 × 80 y luego las doce primeras a 740 × 360. Se añade un control con los ajustes previos y los valores iniciales de exposición y balanceo sobre el nuevo código. El coste se compara dentro de cada fase. Los valores de simulación no equivalen a mediciones en un teléfono ni a una medida objetiva de hiperrealismo.

exposure.cjs ejecuta el código de exposición del juego sobre el atlas real en una trayectoria de seis segundos con giro y linterna próxima a una superficie. Compara las lecturas coincidentes a distintas frecuencias. El archivo compare.log contrasta capturas de las dos revisiones en el 80 % central de cada eje. Las columnas son luminancia, porcentaje casi negro, porcentaje casi blanco y contraste horizontal limitado.

## Reproducción

Usar Node, Python con Playwright, Pillow y NumPy, Chromium con SwiftShader en /tmp/chromium y ../r274 con dist, best.json, capturas y test.log. Ejecutar python build.py para reconstruir desde los parámetros elegidos. Para repetir la búsqueda, retirar iterations.csv, restaurar best.json desde la 274, ejecutar python build.py, python optimize.py 2, bash finish.sh y python compare.py. La comparación de geometría se ejecuta con python verify_map.py.

La variante 73462 quedó primera en las dos resoluciones. En el recorrido de prueba la diferencia máxima de exposición entre las simulaciones de 30 y 120 Hz fue de 0,34 %. La comprobación de seis vistas no detectó cambios en el número de llamadas de dibujo, texturas ni triángulos. Queda pendiente medir FPS y consumo en Android físico.
