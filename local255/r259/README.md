# DEAD SIGHT · Revisión local 259

Desde esta carpeta ejecutar `python fit.py`, `python build.py` y `python verify.py` con NumPy, SciPy, Node y la revisión 258 vecina. El sitio queda en dist. La optimización se realiza durante la compilación.

passes.csv contiene la base y 1.000 pasos conjuntos. En cada paso disminuyó el error de las ocho funciones objetivo respecto a curvas y campos diseñados para el juego. Es una medida numérica anterior a la cuantización, sin equivalencia directa con la percepción humana.

- Cámara y arma siguen los apoyos por distancia con inercia al girar y frenar. Al apuntar se atenúa un 94 % el movimiento añadido.
- Audio de talón y punta con variación por superficie. El jugador deja de emitir pisadas duplicadas.
- Destello, humo y partículas con luz direccional. Sombras de contacto, luz indirecta y detalle de metal, tejido y cuero.
- Color cinematográfico con grano fino. La curva se aproxima con un polinomio de grado cinco y la aberración cromática reutiliza muestras vecinas.

Las pruebas de navegador utilizan Playwright y Chromium local en /tmp/chromium. bench.py 259 utiliza SwiftShader a 512 × 288 con entrada táctil simulada. La captura portrait corresponde a la prueba de arma, sin rotar la pantalla. Las tres muestras de tiempo sirven de diagnóstico y no predicen el rendimiento móvil.
