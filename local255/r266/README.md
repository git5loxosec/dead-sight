# DEAD SIGHT 266 · Residencia 02

dist contiene el juego para servir por HTTPS o localhost. Para reconstruir desde ../r265/dist con Blender 4.3.2, Python, NumPy, SciPy, Pillow y Node ejecutar

    blender -b --factory-startup --python-exit-code 1 -P design.py
    python build.py
    python verify.py
    node check.cjs
    python test.py 2
    python migration.py

Las dos últimas pruebas utilizan Playwright y /tmp/chromium. Los registros se incluyen junto a capturas del motor. layouts.csv recoge 1000 propuestas distintas con diez conjuntos de mobiliario, puntuadas por espacio de paso y proximidad a las zonas de uso. El modelo seleccionado se genera con BMesh, se integra en cuatro mallas existentes y se actualizan las colisiones principales, el sombreado de contacto del suelo y la superficie navegable. Las puertas llevan marcos decorativos. La planta original permanece. Los accesorios pequeños no tienen colisión individual.

Las mediciones de Chromium con renderizado por software no predicen los FPS en un móvil. Los nuevos muebles reutilizan el atlas de madera y colores de vértice. La cerámica y el metal son aproximaciones. El horneado de luz indirecta por habitación y las animaciones direccionales quedan como trabajo futuro.
