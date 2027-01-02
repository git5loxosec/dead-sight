# DEAD SIGHT 264

Juego completo en dist. Probar en localhost o HTTPS. El archivo original de la casa se conserva aparte.

Para reconstruir desde la distribución móvil de la revisión 263 en ../r263/dist, con Blender 4.3.2, Python, ImageMagick y Node instalados, ejecutar

    blender -b -t 3 --python-exit-code 1 -P bake.py
    python build.py
    python verify.py

Blender monta la malla móvil en coordenadas del juego (Y vertical). Se aplican pequeñas deformaciones a los asientos y se trazan rayos contra el conjunto de superficies opacas. Se estima la visibilidad hacia la ventana próxima y la oclusión local. El resultado queda almacenado en los colores de los vértices y en el atlas existente del suelo. Las sombras son estáticas. La rugosidad se modifica en el canal verde de cuatro texturas de materiales.

Pruebas con Playwright y Chromium en /tmp/chromium mediante python test.py 2 y python migration.py. Las métricas de renderizado por software sirven para comprobar la carga de geometría. Los FPS en un teléfono requieren medición en el dispositivo.
