# DEAD SIGHT · Revisión local 260

La compilación reutiliza el motor base de r258 y las modificaciones de r259. En esta carpeta ejecutar python fit.py, python build.py y python verify.py. Requiere NumPy, SciPy, Node y el HTML de r258 (se puede regenerar con python offline.py r258 desde local255).

passes.csv registra 5.000 iteraciones conjuntas de ajuste por bloques para nueve funciones de error, antes de cuantizar. Las mejoras numéricas con respecto a las nuevas curvas y campos objetivo no miden la preferencia visual ni representan 5.000 revisiones manuales. El teléfono recibe el resultado precalculado.

- Resorte amortiguado para frenadas, estabilización de cabeza y retraso de hombro. El torso contrarresta el giro del cuello según la fase real del paso.
- Resonancia de madera e impactos secundarios sobre grava precalculados. Humo y deriva de partículas, contraste por bandas en cuero, metal y tejido, rebote indirecto filtrado por oclusión y grano fino.
- node dynamics.cjs y node motion.cjs prueban cámara, clips y postura. Con Chromium en /tmp/chromium y Playwright, ejecutar python sound_test.py, python migration.py y python bench.py 260.
- Pruebas gráficas por software con entrada táctil a 512 × 288. Los tiempos no representan FPS de Android. La prueba portrait es un primer plano del arma.

El segundo mapa de CGTrader no forma parte del proyecto.
