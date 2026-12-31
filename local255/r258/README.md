# DEAD SIGHT · Revisión local 258

Partida estática y PWA en dist. El HTML independiente sirve de prueba local, sin instalación. Se conserva la revisión 257 publicada.

## Validación
iterations.csv registra 2.500 actualizaciones de bloques independientes por campo. Cada actualización minimiza la energía cuadrática de fidelidad y suavidad para un subconjunto de celdas. Se verifican el descenso estricto y el valor final por recálculo. Las pérdidas de distintos campos tienen escalas independientes. No hay una métrica de fotorrealismo ni 10.000 partidas renderizadas.

- room integra fuentes cálidas y luz de ventana en una rejilla de 48 × 32 × 24 con paredes bloqueantes. El canal alfa compensa la interpolación cerca de los sólidos. La menor resolución puede perder detalle junto a objetos pequeños.
- sky estima las obstrucciones del patio con 48 direcciones y volúmenes simplificados. Las sombras de elementos móviles se siguen calculando en el juego.
- capillary suaviza la humedad a partir de la altura y la exposición. La lámina de agua tiene una respuesta angular distinta del sustrato. El mapa es estático.
- surface integra gradientes de normales periódicos para sarga, cuero y acero. El cálculo de rugosidad del arma se ejecuta después del relieve.

Referencias técnicas consultadas
- https://developer.nvidia.com/gpugems/gpugems2/part-ii-shading-lighting-and-shadows/chapter-14-dynamic-ambient-occlusion-and
- https://seblagarde.wordpress.com/2013/03/19/water-drop-3a-physically-based-wet-surfaces/
- https://google.github.io/filament/main/materials.html
- https://developer.android.com/games/optimize/textures

## Reproducción
Mantener la carpeta hermana r257 con su HTML autónomo y productos de bake257.py. Desde r258 ejecutar python light.py, python build.py y python verify.py. Requiere NumPy, SciPy, ImageMagick y Node. Las pruebas son node motion.cjs, python bench.py 258 y python pwa_test.py con Playwright y Chromium en /tmp/chromium.

El ensayo compara Chromium en SwiftShader a 512 × 288 con entrada táctil emulada. El recuento de llamadas, triángulos y texturas se conserva en las escenas ensayadas. Los tres tiempos del patio incluyen una lectura sincronizada y no miden la velocidad en Android. La prueba de caché se ejecuta por separado sin WebGL.

## Actualización instalada
La 258 conserva el identificador de la aplicación, la ruta de inicio y el alcance del trabajador de la 257. El nuevo instalador verifica el contenido anterior para reutilizar los nueve recursos idénticos y descarga los tres que cambian. Si falla la verificación de la nueva versión, permanece activa la anterior. La aplicación busca cambios al abrir, al volver al primer plano, al recuperar la conexión y cada 15 minutos en primer plano.

Para reproducir la transición con Chromium, ejecutar python migration.py. La prueba usa ambas distribuciones en la misma ruta de bucle local y simula el estado de partida sin renderizar WebGL. Comprueba que la partida siga en la 257, que el regreso al menú abra la 258 y que una recarga sin conexión mantenga la revisión correcta.
