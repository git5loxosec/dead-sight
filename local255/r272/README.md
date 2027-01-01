# DEAD SIGHT 272 · Residencia 02

Prueba local desde dist con un servidor en localhost y la ruta /?map=2. Los archivos experimentales están fuera de dist. El juego usa solo la configuración elegida. La búsqueda no se ejecuta en el teléfono.

La pisada ahora calcula qué fracción del cuadro transcurrió desde el impacto a partir de la distancia recorrida. Esto corrige el desfase de la vibración de la cámara al cambiar los FPS. La respuesta lateral se atenúa en cuclillas. El filtro reduce la separación de color en la periferia y conserva los negros en los dos modos de calidad. Se refuerzan el contacto en el suelo y la iluminación indirecta cálida. El acabado usa los mapas de textura existentes. La linterna no genera sombras dinámicas y puede dejar pasar luz en las esquinas.

## Método

La evaluación utiliza 40 capturas HDR de Chromium con cuatro vistas de la residencia y diez acabados de relieve y rugosidad. Cada fila de iterations.csv ensaya óptica, nitidez, sombras, altas luces, amortiguación, talón y acabado. Se estima la respuesta visual a partir de 350 muestras de luminancia por vista con contraste local y proyección radial aproximados. En cada ensayo se ejecuta el movimiento real de cámara durante dos segundos a 30, 60, 90 y 120 Hz simulados. La calibración mide desplazamiento, giro y variación de velocidad vertical. Se conserva la mejor puntuación acumulada aunque muchas variantes se descartan.

Las dos mejores propuestas de cada bloque de mil se vuelven a medir con el filtro WebGL en cuatro vistas a 160 × 80. Las doce primeras y el control pasan a 740 × 360. El control usa los ajustes previos sobre el código nuevo. Las puntuaciones del muestreo y WebGL están en escalas distintas. Los archivos rank.json y mobile.json contienen el identificador, coste, acumulador de la fase inicial, siete ajustes, energía, retraso y variación, seguidos de luminancia, fracción oscura, fracción saturada, medios tonos y bordes en pasillo, cocina, sala y dormitorio. La fila cero representa el control.

## Reproducción

Se necesitan Node, Python con Playwright, NumPy, Pillow y Chromium en /tmp/chromium. Mantener ../r271 con dist, best.json, capturas y test.log. Para regenerar el juego ejecutar python build.py. Para repetir la búsqueda desde cero retirar iterations.csv, copiar ../r271/best.json a best.json y ejecutar python build.py, python optimize.py 2 y bash finish.sh. Conservar el CSV solo si se reanuda una tanda completa. El script compare.py mide el centro del 80 % de cada eje de las capturas de ambas versiones. Sus columnas indican luminancia media, porcentaje casi negro, porcentaje casi blanco y contraste horizontal limitado. gait.cjs compara el desplazamiento vertical con la referencia de 120 Hz en milímetros RMS durante marcha recta a velocidad constante. Estas pruebas no predicen FPS, consumo ni temperatura en Android.

Resultado seleccionado en ambas resoluciones, propuesta 52131. Se mantiene el acabado 0 y se ajusta la nitidez de las texturas. La búsqueda se reanudó tras 15000 ensayos con la reproducción de audio desactivada en el evaluador. El audio de la aplicación sigue activo. El acumulador de las tablas de comparación no constituye un resultado comparable entre fases. Usar la columna de coste de cada fase.
