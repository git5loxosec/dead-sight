# DEAD SIGHT 268

Juego local completo en dist para servir por HTTPS o localhost. La portada original aparece mientras el juego carga y se declara en Open Graph y Twitter Cards. Su dirección pública se reserva para la futura publicación en git5loxosec.github.io/dead-sight/. La verificación es local.

## Reproducción desde ../r267/dist

Copiar dist de 267, conservar el JPEG cover-268.jpg y ejecutar con Blender 4.3.2, Python, NumPy, SciPy, Pillow, Playwright y Node

    blender -b --factory-startup --python-exit-code 1 -P bounce.py
    python fit.py
    python build.py
    python verify.py
    node check.cjs
    node camera.cjs
    python test.py 2 >test.log
    python motion.py 2
    python migration.py
    python audit.py

El ajuste usa feet.json con trayectorias anteriores al bloqueo de la 267. Las pruebas de navegador usan /tmp/chromium. La comparación requiere final.log de 267. Blender procesa 8193 sondas a 25 cm, 1000 pasadas intercaladas con 200 rayos por punto. El resultado modifica el atlas existente de iluminación y sombra del suelo. No se añaden muestras al shader de iluminación. motion.csv compara 1000 alternativas de ajuste y conserva la serie a 120 Hz para validación. La métrica es la velocidad del objetivo de cinemática inversa durante los primeros 82 ms de apoyo bajo. No mide el movimiento final de la malla. camera.cjs compara la rotación horizontal añadida por el soporte en 1000 maniobras sintéticas a distintas frecuencias. Las mediciones no sustituyen FPS y temperatura en hardware móvil.
