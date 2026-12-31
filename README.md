# DEAD SIGHT · Residencia 01
**Revisión 259** · [Jugar en GitHub Pages](https://git5loxosec.github.io/dead-sight/?app=259)

FPS por equipos contra bots, con controles táctiles. Gana el primer equipo que consiga tres rondas. En móvil, abre el enlace en horizontal con WebGL 2.

En Chrome para Android, pulsa **Instalar** o abre el menú del navegador y elige **Añadir a pantalla de inicio**. La app solicita pantalla completa y busca actualizaciones automáticamente.

La actualización a la 259 se aplica al regresar al menú principal. Comprueba que los créditos muestren **Rev. 259**.

## Estructura

- [Revisión 259](local255/r259/README.md) añade cámara sincronizada, sonido por superficie, polvo y tratamiento de color.
- [Revisión 258](local255/r258/README.md) incluye iluminación indirecta y filtrado de reflejos.

- `dist/` contiene la versión estática publicada en la raíz de la rama `gh-pages`.
- [Revisión 257](local255/r257/README.md) documenta los materiales y las pruebas. El código del motor está en `dist/game.js`.
- `local255/` reúne la revisión 255, los recursos y las revisiones 256 a 259. Los scripts de la raíz conservan el proceso histórico de la revisión 254.
- Para preparar los HTML de las pruebas a partir del repositorio recién clonado, entra en `local255` y ejecuta `python offline.py r256`, `python offline.py r257`, `python offline.py r258` y `python offline.py r259`. El script evita sobrescribir HTML existentes.
- Para servir el juego basta con un alojamiento estático que publique el contenido de `dist/`. Los archivos de desarrollo y los originales de los materiales quedan fuera de Pages.

## Cambios

Iluminación basada en HDRI, terreno fotogramétrico, charcos según la altura, materiales de equipo, vegetación y movimiento sincronizado con la distancia recorrida. La revisión 257 se probó con Chromium y renderizado por software. Los tiempos de esas pruebas no equivalen al rendimiento de un teléfono físico.

## Créditos
Los créditos, enlaces de atribución y avisos de licencia se conservan en index.html. Los modelos SWAT de Mateusz Woliński y StG 44 de ELIZION están adaptados bajo CC BY 4.0. Los demás recursos conservan sus licencias de origen.
