# DEAD SIGHT · 256

La prueba se mantiene local. La carpeta dist contiene los recursos para alojamiento estático. El HTML independiente permite probar la revisión sin servidor.

## Recursos CC0

- [Damaged Plaster](https://polyhaven.com/a/damaged_plaster) de Amal Kumar. Revestimiento de muros, 1,85 m por repetición.
- [Old Wooden Floor 02](https://polyhaven.com/a/old_wooden_floor_02) de Charlotte Baglioni y Jenelle van Heerden. Entarimado de planta baja y alta, 2,03 m por repetición.

Los seis JPEG de origen de Poly Haven se verificaron con las sumas del catálogo. Los archivos WebP integrados en el juego usan color sRGB 1024², normales OpenGL y rugosidad lineales 512². Los materiales no necesitan conexiones al jugar. Los marcos, vigas y pequeñas piezas de piedra conservan sus materiales anteriores.

## Reconstrucción

Desde local255 con la revisión 255 y sus archivos originales, ejecutar `node r256/materials.cjs` con ImageMagick y los JPEG en scans. Después, desde r256, ejecutar `python check.py` con Playwright y Chromium en /tmp/chromium. El script regenera las capturas y verifica los errores WebGL y la trayectoria de recarga.
