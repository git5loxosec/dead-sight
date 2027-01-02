# DEAD SIGHT

[![DEAD SIGHT · Entrar en Residencia 02](dist/cover-268.jpg)](https://git5loxosec.github.io/dead-sight/)

**[Jugar en el navegador](https://git5loxosec.github.io/dead-sight/)** · [Cómo se hizo](#cómo-se-hizo) · [Pruebas](#pruebas-y-recuento)

![Visitas aproximadas al README](https://komarev.com/ghpvc/?username=git5loxosec-dead-sight&label=Visitas&color=625648&style=flat-square)

Una casa con poca luz, una linterna montada en el rifle y una cámara sujeta al pecho. DEAD SIGHT es un FPS táctico contra bots. Elige equipos de uno, dos o tres integrantes y gana tres rondas. **Residencia 02** es el único escenario de esta edición.

## Revisión 281

La óptica bodycam pasa a ser permanente y deja de depender de un interruptor en Ajustes. Se conserva el tratamiento de gran angular, distorsión, aberración cromática, viñeta, grano e interferencia en los modos gráficos compatibles. Al apuntar, la intensidad óptica se reduce gradualmente —sin apagar la identidad bodycam— para mantener la legibilidad y la precisión. También se mantiene el movimiento del soporte de pecho.

## Revisión 280

La óptica corporal ahora usa un campo de visión ultraamplio, distorsión de barril, aberración cromática, grano, interferencia y líneas de sensor también en el modo gráfico ligero. El soporte de pecho aporta más movimiento al andar y girar. Se redujo la exposición adaptativa en interiores y se reforzó el haz de la linterna. El título del navegador muestra solo DEAD SIGHT.

Los bots ahora mantienen una velocidad de base más alta, realizan variantes de paso y giran con más decisión al detectar o perder contacto visual. Las reacciones bruscas duran un breve intervalo y se vuelven a regular después.

## Revisión 278

Los bots moderan el giro del cuerpo, buscan espacio antes de desplazarse lateralmente y retoman la ruta al perder contacto visual. La marcha hacia atrás usa pasos más cortos y el torso acompaña los giros. El audio se activa desde el toque de inicio y vuelve a intentar la reproducción si el navegador lo suspende. Se refinó el detalle de doce texturas y el relieve del yeso y las telas.

La prueba de esta revisión consiste en 100.000 pasos de simulación por versión. Se contabiliza aparte del historial de variantes gráficas de las revisiones 270 a 277.

## Jugar en el teléfono

1. Abre el juego en horizontal en un navegador con WebGL 2 y DecompressionStream.
2. En Chrome para Android, elige **Instalar aplicación** o **Añadir a pantalla de inicio**. Deja que termine la primera descarga antes de desconectarte.
3. Al volver con internet, la app busca cambios. Si hay una partida en curso, vuelve al menú para aplicar la nueva versión. Comprueba la revisión en los créditos.

Prueba un giro junto a la ventana y vuelve a mirar hacia el interior. El sensor recupera la luz gradualmente. Apaga la linterna para distinguir la luz ambiental de la que sigue al arma. Al apuntar se reduce la distorsión de la lente.

### Calidad recomendada

| Modo | Cuándo usarlo |
| --- | --- |
| Automática | Empieza aquí. Usa la memoria aproximada y el número de procesadores lógicos cuando el navegador los comparte. Durante la partida manda la tasa de fotogramas. |
| Fluida | Mantiene el filtro óptico simplificado y limita el lado largo a 960 píxeles. |
| Ligera | Para equipos con poca memoria o tirones. Usa entre 480 y 640 píxeles de límite interno, conserva la lente y prescinde del polvo ambiental. |
| Alta | Prioriza detalle y deja la resolución fuera del ajuste automático. |

En Ajustes, activa **Mostrar FPS y resolución**. Con dos lecturas seguidas por debajo de 27 FPS se reduce la resolución interna salvo en Alta. Se necesitan seis lecturas con margen para subir un escalón. Los controles y el menú conservan la resolución del navegador. El ajuste es local. No se solicita el modelo de teléfono ni se transmite información del dispositivo.

Con hasta 2 GB reportados o hasta cuatro procesadores lógicos en pantalla táctil, el juego parte de un presupuesto más bajo para sombras y filtrado. La memoria comunicada por el navegador es aproximada. Si el rendimiento sigue siendo bajo, prueba equipos de un integrante y desactiva la óptica. No hay una tasa de FPS garantizada.

## Cómo se hizo

La dirección creativa y las pruebas en teléfono han guiado el trabajo de git5loxosec. ChatGPT y Codex de OpenAI asistieron en la programación, las pruebas automatizadas y la documentación. La dirección visual busca una grabación cruda de cámara corporal. La portada se incorporó en la revisión 268. No se conserva aquí un registro completo de los modelos de IA ni del prompt de generación de la portada.

| Etapa | Herramientas y decisiones |
| --- | --- |
| Escenario | Blender 4.3.2 y Python para trabajar con la malla, ajustar mobiliario, trazar rayos y estimar luz indirecta y oclusión. Ver revisiones [264](https://github.com/git5loxosec/dead-sight/tree/main/local255/r264), [266](https://github.com/git5loxosec/dead-sight/tree/main/local255/r266) y [268](https://github.com/git5loxosec/dead-sight/tree/main/local255/r268). |
| Preparación | NumPy, SciPy, Pillow e ImageMagick para procesar geometría, mapas de luz, imágenes y capturas. Node.js para empaquetar y verificar recursos. |
| Motor | HTML, CSS, JavaScript, Three.js, WebGL 2 y GLSL. Modelos GLB, texturas KTX2 y transcodificador Basis Universal en WebAssembly. Web Audio para el sonido. |
| Móvil | Geometría cuantizada y agrupada por sectores, descarte de elementos ocultos y luz precalculada en residencia02.ds. La distorsión, la nitidez y el grano se combinan en el filtro de cámara. |
| Entrega | GitHub para el código y GitHub Pages para servir el contenido de dist desde gh-pages. Manifiesto web, service worker y Cache Storage para instalación, actualización y juego sin conexión. |

### De los prompts al juego

Extractos literales de instrucciones del creador y su traducción a decisiones técnicas.

> No se ve como un bodycam,  deberia verse como un lente de bodycam.

Se ajustaron la proyección radial y la separación de color hacia los bordes. El desplazamiento vertical, la inclinación y el retardo del soporte se prueban al caminar, girar, frenar y apuntar.

> La clave para el hiperrealismo esta en la iluminación y efectos de camara

La revisión **277** concentra las sombras junto a las patas de los muebles y extiende una penumbra suave. Limita el rebote en zonas ocluidas y adapta la exposición según la magnitud del cambio de luz. El filtro reduce el realce de texturas en la periferia de la lente. Conserva los archivos de textura originales.

> Elimina Residencia 1. Residencia 2 será la principal

La instalación solo guarda el nivel actual. El nombre Residencia 02 conserva la historia del segundo mapa.

## Pruebas y recuento

| Revisiones | Variantes por revisión | Total |
| --- | ---: | ---: |
| 270 y 271 | 1.000 | 2.000 |
| 272 a 276 | 100.000 | 500.000 |
| 277 | 100.000 | 100.000 |
| **Total con registros CSV locales en este tramo** | | **602.000** |

Cada fila representa una combinación evaluada. Los métodos cambiaron entre versiones. El recuento excluye peticiones sin registro, pasadas de iluminación de Blender, fotogramas, partidas y repeticiones de validación.

En la 277 se prueban once variables sobre cuatro vistas y diez acabados. La primera criba usa muestras de 40 imágenes HDR, una transición de exposición y movimiento simulado a 30, 60, 90 y 120 Hz. Se procesan en WebGL dos candidatos de cada millar a 160 × 80 y se comparan doce finalistas a 740 × 360 con una referencia de parámetros. Una puntuación menor indica mejor ajuste a los criterios del ensayo. La comparación con la versión anterior se hace por separado.

Playwright, Chromium y SwiftShader permiten repetir las escenas y comprobar la caché. Las llamadas de dibujo, triángulos y texturas ayudan a detectar regresiones. Para conocer los FPS y el calentamiento hace falta medir en un teléfono físico.

## Ejecutar en local

Con Python 3 instalado, desde la raíz del proyecto ejecuta `python3 -m http.server 8080 --bind 127.0.0.1 --directory dist` y abre [localhost](http://localhost:8080/). Para instalar desde otro dispositivo se necesita un origen seguro con HTTPS. Los registros y las pruebas quedan fuera de la descarga del juego.

La insignia de [Komarev](https://github.com/antonkomarev/github-profile-views-counter) cuenta solicitudes de imagen desde su activación. Las cachés, los robots y las recargas afectan el resultado. No mide jugadores ni visitantes únicos. El juego funciona sin contactar con este contador.

## Créditos y licencias

- Operador SWAT de Mateusz Woliński y StG 44 de ELIZION adaptados bajo CC BY 4.0. Enlaces y atribuciones en el juego.
- Arquitectura de Residencia 02 adaptada de [Atmospheric House Asset Pack Base mesh](https://www.cgtrader.com/free-3d-models/interior/house-interior/atmospheric-house-asset-pack-base-mesh), Dream784, CGTrader 5934905. [Royalty Free License, No AI](https://www.cgtrader.com/pages/terms-and-conditions). Incorporada como parte del juego. No se autoriza la extracción ni la redistribución independiente del modelo ni su uso para aprendizaje automático.
- Mobiliario, superficies e iluminación de entorno de [Poly Haven](https://polyhaven.com/license), CC0. Los materiales de las revisiones anteriores conservan sus licencias de origen.

- [SWAT Operator](https://sketchfab.com/3d-models/swat-operator-9e82fabf26194896b5ad4a364d864eab) y [StG 44](https://sketchfab.com/3d-models/stg-44-sturmgewehr-fa37bef729e141a6a29bb022a3e0be41) bajo [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Se adaptaron mallas, texturas y animaciones. Clips de Mixamo incorporados mediante Soldier de Three.js.
- Tipografía [Barlow](https://github.com/jpt/barlow). Los avisos de atribución y licencias se conservan en dist/index.html. El archivo editable de la vivienda permanece privado.
