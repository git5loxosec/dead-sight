# DEAD SIGHT 278

Para ejecutar el juego basta con servir dist. Para reconstruirlo, descomprime las revisiones 277 y 278 en carpetas hermanas r277 y r278. Desde r278 ejecuta python build.py con NumPy, SciPy, Pillow y Node.js instalados.

- node cycle.cjs >cycle.log y node cycle.cjs ../r277/dist/game.js >baseline.log. Se usan 36 combinaciones de tres dificultades, tres tamaños de equipo y cuatro frecuencias de simulación. Cada versión completa 28 bloques de 2778 pasos y ocho de 2777. Se verifica posición válida en cada paso. El pico de giro medido pasa de 38,03 a 5,40 rad/s. Es un límite programado, no una medida de inteligencia.
- Con Playwright y Chromium con SwiftShader en /tmp/chromium, ejecutar python audio.py 2 >audio.log, python test.py 2 >test.log y python migration.py >migration.log. Ejecutar python audit.py para validar los registros y las firmas de caché.
- La prueba táctil mide la señal tras el compresor en la primera ronda, después de suspender el contexto y tocar el juego y tras pausar y continuar. No reproduce todas las políticas de audio de Android. No se midieron FPS en teléfonos físicos.
- Se realza la luminancia local de doce imágenes JPEG antes del empaquetado y se ajusta el relieve de los materiales. Sin cambio de resolución ni nuevas muestras del shader. El paquete del nivel aumenta unos 52 KiB.
