# DEAD SIGHT 265 · Revisión local

dist contiene el juego completo para servir por localhost o HTTPS. Mantener la distribución original 264 en ../r264/dist para reconstruir. No requiere el modelo fuente.

## Distribución

Ejecutar python layout.py y python build.py con NumPy, SciPy, Pillow y Node. layouts.csv registra las 1000 alternativas de la búsqueda final con semilla 265, las posiciones de siete muebles, puntuación y mejor resultado acumulado. Primero se muestrea la región permitida, después se refina la mejor alternativa. El criterio combina área conectada, separación de accesos y apariciones y proximidad a posiciones funcionales. La puntuación es una heurística interna. No mide calidad artística. El nuevo mapa conserva la planta y redistribuye el mobiliario. Se reconstruyó la máscara de movimiento, se trasladaron colisiones y se adaptaron las sombras de contacto en el atlas. La iluminación por vértice de los muebles se conserva. Las tres camas reciben almohada y cobertor dentro de su malla, con colisión a distinta altura para cabecero y colchón.

## Verificación

python verify.py comprueba integridad de los recursos y geometría. node check.cjs verifica el grafo, los recorridos en ambos sentidos y simula partidas de ambos mapas. python test.py 2 comprueba WebGL. python migration.py verifica la migración local desde 264. Las dos últimas pruebas utilizan Playwright con Chromium en /tmp/chromium. La prueba gráfica por software no mide FPS ni consumo de batería en Android. La revisión no se ha publicado.
