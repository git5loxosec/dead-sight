# DEAD SIGHT · Revisión 261

[Residencia 01](https://git5loxosec.github.io/dead-sight/?app=261&map=1) · [Residencia 02](https://git5loxosec.github.io/dead-sight/?app=261&map=2)

FPS táctico en primera persona contra bots. Elige el mapa en el menú y juega en equipos de uno, dos o tres. Gana tres rondas para cerrar la partida. Abre el juego en horizontal con WebGL 2 y un navegador moderno compatible con DecompressionStream.

En Chrome para Android, usa **Instalar** o **Añadir a pantalla de inicio**. La aplicación guarda ambos mapas para uso sin conexión. Las actualizaciones se descargan al abrir la app con internet y se aplican en el menú para respetar la partida activa. La versión aparece en los créditos. Cambiar de mapa vuelve a cargar el juego para liberar los recursos gráficos del anterior.

## Cambios

La [revisión 260](local255/r260/README.md) ajustó el movimiento de cámara y hombros, la postura al apuntar y los sonidos de contacto. La 261 introduce una segunda residencia amueblada, con rutas de combate, colisiones y luz indirecta propias. La edición para móviles agrupa la geometría por sector, cuantiza posiciones, normales y coordenadas de textura y descarta objetos ocultos por tabiques. La iluminación de ventanas se calcula durante la preparación del nivel.

## Ejecución y pruebas

Sirve la carpeta `dist/` por HTTPS o en localhost. La rama `gh-pages` publica su contenido. El proyecto editable de la segunda casa se conserva en privado. La versión distribuible ya incluye el nivel compilado.

En `local255/r261`, `node sim.cjs` ejercita los dos mapas y los tamaños de equipo. `python verify.py` verifica los recursos y las 5.000 iteraciones del cálculo de luz. Cada paso reduce el error de difusión de una parte del campo. La cifra no mide calidad perceptual. Las pruebas de Chromium usan Playwright y SwiftShader. Sus tiempos no predicen los FPS de Android.

## Créditos y licencias

- Operador SWAT de Mateusz Woliński y StG 44 de ELIZION adaptados bajo CC BY 4.0. Enlaces y atribuciones en el juego.
- Arquitectura de Residencia 02 adaptada de [Atmospheric House Asset Pack Base mesh](https://www.cgtrader.com/free-3d-models/interior/house-interior/atmospheric-house-asset-pack-base-mesh), Dream784, CGTrader 5934905. [Royalty Free License, No AI](https://www.cgtrader.com/pages/terms-and-conditions). Incorporada como parte del juego. No se autoriza la extracción ni la redistribución independiente del modelo ni su uso para aprendizaje automático.
- Mobiliario, superficies e iluminación de entorno de [Poly Haven](https://polyhaven.com/license), CC0. Los materiales de las revisiones anteriores conservan sus licencias de origen.
