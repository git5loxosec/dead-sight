# DEAD SIGHT 270 · local

El juego completo está en dist. Para probar con servidor local o HTTPS usar la ruta /?map=2. La versión pública al preparar este paquete es la 269.

## Cambios

Se ajusta el alcance y la apertura del foco del arma según el primer impacto y se acelera la reacción al acercarse a una pared. El sombreado de contacto del suelo decae hacia la parte baja de los muros. El acabado de imagen controla sombras y altas luces, limita el enfoque periférico y reduce el grano. El objetivo conserva el centro y las esquinas de la imagen sin agregar lecturas de textura. Se ajustan la amortiguación del soporte y la respuesta vertical al talón. La linterna sigue sin sombras dinámicas y puede iluminar bordes tras las esquinas.

## Búsqueda

Se capturaron cuatro vistas lineales de Residencia 02 en Chromium, con y sin linterna según la escena. Cada una de las 1000 propuestas del archivo iterations.csv vuelve a procesar esas cuatro capturas en el shader a 160 × 80. Se evalúan claridad de bordes, luminancia, recorte, detalle en sombras y curvatura. Cada propuesta también simula dos segundos de desplazamiento, giro, frenada y apuntado a 30, 60, 90 y 120 Hz. Se evalúa la oscilación vertical y horizontal de la cámara y la variación de la velocidad vertical. Los primeros 300 casos incluyen la referencia inicial de desarrollo y una búsqueda amplia. Los restantes exploran alrededor del mejor resultado. La función de coste es interna. No equivale a una medida de realismo percibido ni a FPS físicos. Los cambios de iluminación del escenario se aplican antes de capturar las cuatro vistas y se mantienen constantes durante la calibración. La propuesta 962 se seleccionó por menor coste.

## Repetición

Copiar dist de la revisión 269 en ../r269/dist y en dist. Para reproducir la búsqueda, apartar best.json y ejecutar python build.py, python optimize.py 2 y python build.py de nuevo. Con best.json incluido basta el último paso. Se necesitan Node y Python con Playwright y Chromium en /tmp/chromium. Los scripts de prueba son test.py 2, hud.py 2, migration.py y check.cjs. audit.py compara los registros con ../r269/test.log. La vista previa social conserva cover-268.jpg. No se cambió el modelo de la casa.
