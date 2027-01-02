# DEAD SIGHT 273 · Residencia 02

Prueba local desde dist con un servidor en localhost y la ruta /?map=2. Los archivos experimentales están fuera de dist. El juego usa solo la configuración elegida. La búsqueda no se ejecuta en el teléfono.

Se retiran las dos mallas de escaleras, un panel de vidrio sin marco y su herraje. Se rehacen los encuentros de las paredes, los laterales de ambos tramos y sus molduras. Se modifica el mapa de navegación y se recalcula la oclusión de contacto local. Las capturas south, north, join y pane documentan estas zonas. El botón Compartir copia la URL pública del mapa seleccionado sin parámetros de sesión. Antes de publicar, ese enlace seguirá abriendo la revisión pública anterior.

Se ajustaron la transferencia de la pisada lateral, la franja de color en la periferia y el rebote de la luz. La linterna no genera sombras dinámicas. Se conservan los archivos de textura existentes y se ensayan diez acabados.

## Método

La evaluación utiliza 40 capturas HDR de Chromium con cuatro vistas de la residencia y diez acabados de relieve y rugosidad. Cada fila de iterations.csv ensaya óptica, nitidez, sombras, altas luces, amortiguación, talón y acabado. Se estima la respuesta visual a partir de 350 muestras de luminancia por vista con contraste local y proyección radial aproximados. En cada ensayo se ejecuta el movimiento real de cámara durante dos segundos a 30, 60, 90 y 120 Hz simulados. La calibración mide desplazamiento, giro y variación de velocidad vertical. Se conserva la mejor puntuación acumulada aunque muchas variantes se descartan.

Las dos mejores propuestas de cada bloque de mil se vuelven a medir con el filtro WebGL en cuatro vistas a 160 × 80. Las doce primeras y el control pasan a 740 × 360. El control usa los ajustes previos sobre el código nuevo. Las puntuaciones del muestreo y WebGL están en escalas distintas. Los archivos rank.json y mobile.json contienen el identificador, coste, acumulador de la fase inicial, siete ajustes, energía, retraso y variación, seguidos de luminancia, fracción oscura, fracción saturada, medios tonos y bordes en pasillo, cocina, sala y dormitorio. La fila cero representa el control.

## Reproducción

Se necesitan Node, Python con Playwright, NumPy, SciPy, Pillow y Chromium en /tmp/chromium. Mantener ../r272 con dist, best.json, capturas y test.log. Para regenerar el juego ejecutar python build.py. Para repetir la búsqueda desde cero retirar iterations.csv, copiar ../r272/best.json a best.json y ejecutar python build.py, python optimize.py 2 y bash finish.sh. Conservar el CSV solo si se reanuda una tanda completa. El script compare.py mide el centro del 80 % de cada eje de las capturas de ambas versiones. Sus columnas indican luminancia media, porcentaje casi negro, porcentaje casi blanco y contraste horizontal limitado. gait.cjs compara el desplazamiento vertical con la referencia de 120 Hz en milímetros RMS durante marcha recta a velocidad constante. Estas pruebas no predicen FPS, consumo ni temperatura en Android.

La búsqueda inicial utiliza las capturas tras eliminar las escaleras. Los remates de pared se completaron durante la búsqueda. La segunda evaluación de las doce finalistas en resolución móvil se realiza con el mapa terminado. Para revisar las modificaciones ejecutar python verify_map.py, python rooms.py 2 y python sharetest.py. El test del portapapeles aísla la interfaz del motor 3D. El navegador de pruebas requiere sus bibliotecas de SwiftShader. Las medidas sobre imágenes son aproximaciones visuales y no equivalen a una evaluación humana.

La configuración elegida fue la 59341. Conserva los mapas de textura, con cambios de nitidez y respuesta tonal. La geometría final elimina caras ocultas y agrupa las molduras con los materiales de madera por zona. Se comprobó la equivalencia de los datos activos antes y después de compactar el archivo. El ensayo de seis cámaras corresponde a la geometría final. Las pruebas de la interfaz con linterna se realizaron antes de la última redistribución de lotes. Las capturas de los pasos se tomaron con exposición de inspección y sin el arma visible.
