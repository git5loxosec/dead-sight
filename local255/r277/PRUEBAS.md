# Revisión 277 · Registro local

El juego compilado está en dist. Para jugar basta con esa carpeta. Los scripts reconstruyen los cambios a partir de las revisiones locales anteriores.

## Repetir las pruebas

En directorios hermanos r275, r276 y r277, descomprimir las revisiones respectivas. La 275 aporta el nivel anterior al sombreado de contacto para evitar acumular sombras. La 276 aporta el código, los ajustes, las capturas y la caché de referencia. Trabajar desde r277 con Node.js, Python, SciPy, NumPy, Pillow, Playwright y Chromium con SwiftShader en /tmp/chromium.

- Ejecutar `bash finalcheck.sh`, `node device.cjs`, `python device.py 2` y `python verify_map.py` para comprobar la compilación, los perfiles y las colisiones.
- Para repetir la búsqueda en una copia limpia, apartar iterations.csv, copiar ../r276/best.json a best.json y ejecutar `python build.py && python optimize.py 2 && bash finish.sh`. Usar un entorno de pruebas sin limitaciones simuladas de RAM ni CPU. El controlador adaptativo se añadió tras la búsqueda. La calibración se hizo en calidad completa, con el tamaño de render fijado por el ensayo.
- El registro recounts.csv identifica los ocho archivos locales por su SHA-256. iterations.csv contiene la tanda actual. Los finalistas se conservan en rank.json y mobile.json. La variante 90563 obtuvo 1,9030 frente a 1,9219 con la calibración anterior sobre el render nuevo. El resultado es un coste heurístico.
- La prueba de movimiento a 3,5 m/s dio un pico medio de cabeceo de 0,435° al frenar frente a 0,468° en la 276. Ver braking.log. El mapa de luz ajustó 26.852 elementos de oclusión respecto a la base de la 275.
- audit.py compara llamadas, triángulos y texturas de seis vistas. Las tres diferencias fueron cero en cada vista. Los tiempos de calentamiento de test.log se tomaron con varias pruebas simultáneas en render por software. No sirven para comparar FPS.
- device.cjs inyecta secuencias de FPS. device.py simula el valor de memoria que comunica el navegador, sin limitar físicamente la RAM. El fotograma a 480 × 233 se dibujó sin error WebGL. No se probaron teléfonos físicos.
- Para validar en Android, comparar la misma ruta con equipos del mismo tamaño y linterna encendida. Anotar resolución y FPS al minuto y a los diez minutos en Automática y Ligera. Conservar Alta como referencia en equipos potentes.
