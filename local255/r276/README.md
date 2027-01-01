# DEAD SIGHT 276 · Residencia 02

Juego local en dist. Servir en localhost o con HTTPS. Las pruebas y la búsqueda quedan fuera del juego instalado.

La revisión proyecta los triángulos de la parte inferior de los muebles sobre el canal de oclusión del mapa de luz existente, a intervalos de 5 cm. Dos radios de filtrado producen una sombra próxima y una transición difusa. Se verificó que solo varía este canal dentro del paquete de nivel. No hay lecturas de textura adicionales. La linterna suaviza el perímetro del haz a corta distancia. Las sombras son precalculadas y puede seguir viéndose luz en esquinas.

La adaptación del sensor diferencia entre una variación pequeña y un cambio brusco de luminosidad. El movimiento de la cámara incluye la velocidad del soporte en la respuesta al frenado. Se revisó la proyección radial en los dos modos de calidad, la desviación de color periférica y la nitidez de las superficies cerca de aristas de alto contraste. Se conservaron las texturas fuente.

## Método y límites

iterations.csv registra 100.000 combinaciones de once variables. Se evalúan cuatro vistas con 350 muestras por vista sobre 40 capturas HDR de diez acabados. Cada propuesta pasa por una transición sintética de exposición de 120 pasos y una secuencia de marcha, giro, frenada y apuntado a 30, 60, 90 y 120 Hz simulados. Se puntúan el detalle, la exposición, la estabilidad de la inclinación, la respuesta al giro y la variación de velocidad vertical. Son aproximaciones, no 100.000 partidas.

Se procesan con el filtro WebGL las dos mejores de cada millar a 160 × 80. Las doce primeras se vuelven a evaluar a 740 × 360. La referencia cero en rank.json y mobile.json utiliza los ajustes anteriores sobre el nuevo motor. Los costes se comparan dentro de cada fase. Las capturas finales se comparan con las de la 275. No se mide el rendimiento de un teléfono físico.

exposure.log compara la exposición en una trayectoria con giros y linterna cerca de una superficie. braking.log indica el pico de inclinación, la variación acumulada entre 1 y 1,8 segundos y el máximo residual tras 2,5 segundos, en grados promediados sobre las cuatro frecuencias. Los registros de draw calls, triángulos y texturas se comparan en seis vistas.

## Reproducción

Se necesitan Node, Python con SciPy, NumPy, Pillow y Playwright, Chromium con SwiftShader en /tmp/chromium y ../r275 con dist, best.json, capturas y test.log. Ejecutar python build.py para regenerar la revisión. Para repetir la búsqueda apartar iterations.csv, copiar ../r275/best.json a best.json y ejecutar python build.py --search, python optimize.py 2, bash finish.sh, python compare.py y python validate_light.py. La prueba de actualización local parte de la 275.

El ensayo final se repitió excluyendo el control de las doce plazas de candidatas. Se seleccionó la variante 3942. Tras la búsqueda se ajustó la amortiguación del cabeceo en las frenadas fuertes. El modo --search de build.py reproduce la respuesta anterior a esa corrección. El paquete jugable incluye la corrección final. Ejecutar bash finalcheck.sh para repetir las pruebas del juego elegido.
