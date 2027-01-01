# DEAD SIGHT 269 · local

Servir dist por HTTPS o localhost. Elegir Residencia 02 y entrar en una ronda. La linterna comienza encendida al cargar la página. El botón junto a pausa y la tecla F alternan el estado. Se conserva la selección al pausar y entre rondas. Para ver la proyección curva mantener activa la óptica de cámara corporal. El control de movimiento regula la oscilación independientemente de la óptica.

La versión 269 mueve la puesta en escena del menú al interior del vestíbulo. Ajusta la proyección radial según la relación de aspecto y utiliza un filtro de una lectura por píxel en modo económico. La luz cónica orientada por el rifle tiene alcance limitado por el primer impacto del eje central. No proyecta sombras dinámicas y puede haber fugas en bordes. El avatar de menú y el arma comparten el accesorio. Se añaden impulsos del talón, transferencia de peso, compensación del rifle y movimiento lateral del soporte. Los pasos de otros operadores reutilizan las muestras de contacto, con filtrado tras obstáculos, una segunda reflexión de sala y ataques suavizados.

## Reproducción

Conservar ../r268/dist y copiar su contenido en dist. Ejecutar python build.py y node check.cjs. Las pruebas Python usan Playwright y Chromium en /tmp/chromium. Ejecutar menu.py 2, test.py 2, hud.py 2, hud.py 1, migration.py, cycle.py 2, audio.py y node camera.cjs. Redirigir la salida a los registros correspondientes. El script audit.py verifica la caché y los resultados guardados.

## Alcance

Cada índice del ciclo vincula la comprobación geométrica del rifle del menú, un fotograma WebGL reducido de 160 × 80 con cambios de pose, cámara, calidad, sonido y luz, y una prueba de señal sin conexión. Los 500 casos por área se procesan por lotes. Las capturas independientes de menú usan 740 × 360 y 393 × 852. La prueba de audio mide señal digital y picos, no evalúa altavoces reales. Los intervalos de 30, 60, 90 y 120 Hz son simulados. No representan FPS del teléfono. Los registros de renderizado comparan seis vistas con la revisión 268. Las pruebas detectan regresiones técnicas y la naturalidad del movimiento requiere validación perceptual en el dispositivo.
