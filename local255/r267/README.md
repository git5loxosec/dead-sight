# DEAD SIGHT 267 · versión local

La carpeta dist contiene el juego completo para servir en localhost o HTTPS. La referencia para reconstruir es ../r266/dist. Se conserva la geometría de ambos mapas y el código de simulación de partidas.

## Trabajo realizado

- Blender 4.3.2 y mathutils.bvhtree. 1917 sondas de altura media y 1000 direcciones por sonda. Un rebote difuso aproximado usa el campo de iluminación previo en la primera superficie y las ventanas como fuentes. El resultado se interpola y se integra en los canales existentes. convergence.csv incluye la distancia respecto a la última muestra acumulada. Es una aproximación estática en planta, no una solución de Cycles por texel.
- Se distingue la respuesta física de suelo, tejido, madera y yeso. Se mantienen los atlas existentes de muebles. Parte de los accesorios sigue compartiendo acabados.
- El desplazamiento lateral y diagonal modifica el objetivo de la pierna y el giro del torso. Se limita la deriva del pie durante el apoyo. La frenada afecta la columna. La cámara corporal incorpora un oscilador amortiguado excitado por el talón. La frecuencia del paso depende de postura y dirección.
- Tres mapas de color se codifican en KTX2 con mipmaps. El cargador de Three.js 160 selecciona el formato en función del dispositivo. Reservar un solo worker y liberarlo tras la carga limita la concurrencia. Los demás mapas conservan JPEG.
- Al abrir la aplicación instalada se verifica la nueva caché. Los binarios del transcodificador se guardan localmente para el modo sin conexión.

## Reproducción

Con Node, Blender, NumPy, SciPy y Playwright, ejecutar npm ci y dar permiso de ejecución al binario Linux de basisu si hace falta. Los ensayos usan /tmp/chromium. Sobre una copia de la carpeta dist de 266 ejecutar en orden

    blender -b --factory-startup --python-exit-code 1 -P bounce.py
    python encode.py
    node loader.cjs
    python pack.py
    python build.py
    python verify.py
    node check.cjs
    python motion.py 2
    python migration.py
    python test.py 2

fit.json contiene el ajuste elegido. Para repetir la búsqueda usar python collect.py 2, python fit.py y volver a construir con python build.py. Se capturan trayectorias de ambos pies antes del ajuste de apoyo en cinco maniobras a cuatro frecuencias. fit.py evalúa 1000 pares de duración y radio de apoyo, con penalización por aceleración y alcance. Reserva la serie a 120 Hz para validación. La velocidad es la del objetivo IK en los primeros 82 ms de apoyo bajo, no la del pie final después del solucionador. Los Hz son intervalos simulados. Chromium por software no mide rendimiento ni temperatura de un teléfono.

## Dependencias

Three.js se distribuye bajo MIT, licencia incluida en ktx.js. Basis Universal de Binomial se distribuye bajo Apache 2.0, ver Basis-LICENSE.txt.

La base de la 265 está en dist del commit e708c3f209ff62cdb31494a1c24a88bd9b1641e1. Copiar esa carpeta en local255/r265/dist y en local255/r266/dist para reconstruir 266 con sus scripts antes de reconstruir 267. La versión lista para jugar está en dist en la raíz del repositorio.
