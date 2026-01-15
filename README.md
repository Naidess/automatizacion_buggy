# Prueba: CP N° 01 - Votación > Votación sin comentario

Este pequeño proyecto contiene un script de Selenium en Python que automatiza el caso de prueba:

- Precondición: usuario con sesión iniciada y vista de un auto seleccionado
- Resultado esperado:
  - El voto se registra correctamente
  - La cantidad total de votos aumenta en 1
  - No se agrega ningún comentario a la tabla de comentarios

Archivos:
- `selenium_tests/tests_votos.py`: script principal (ejecutable)
- `requisitos.txt`: dependencias

## Instrucciones para replicar la prueba (Windows PowerShell):

1. **Instalar dependencias**:

   ```powershell
   pip install selenium webdriver-manager
   ```

2. **Ejecutar la prueba** (usando Python del sistema):

   ```powershell
   python selenium_tests/tests_votos.py --caso cp01 --usuario Rob133 --contrasena Hola12345!
   ```

   - El usuario por defecto es `Rob133` y la contraseña `Hola12345!`.
   - Si deseas usar otro usuario, modifica los argumentos `--usuario` y `--contrasena`.
   - Para ejecutar en modo headless (sin abrir ventana del navegador), agrega `--headless` al comando.
   - El navegador se mantendrá abierto 5 segundos al final para que puedas verificar visualmente que el voto se registró correctamente.

## Creando un nuevo usuario para pruebas adicionales

Si deseas probar el voto nuevamente (por ejemplo, con un usuario que no haya votado aún):

1. Ve a https://buggy.justtestit.org/register en tu navegador.
2. Crea un nuevo usuario manualmente completando el formulario de registro.
3. Actualiza el código en `selenium_tests/tests_votos.py`, cambiando los valores por defecto de `--usuario` y `--contrasena` en la función `main()`.

   Por ejemplo, cambia estas líneas:

   ```python
   parser.add_argument('--usuario', default='Rob133', help='Usuario para login (default: Rob133)')
   parser.add_argument('--contrasena', default='Hola12345!', help='Contraseña para login (default: Hola12345!)')
   ```

   A los datos del nuevo usuario que creaste.

4. Ejecuta la prueba con el nuevo usuario:

   ```powershell
   python selenium_tests/tests_votos.py --caso cp01 --usuario tu_nuevo_usuario --contrasena tu_nueva_contrasena
   ```

Esto permitirá probar el flujo completo de votación con un usuario fresco.

## Notas:
- Asegúrate de tener Google Chrome instalado, ya que el script lo utiliza para controlar el navegador.
- Si Chrome no está instalado en la ruta por defecto (`C:\Program Files\Google\Chrome\Application\chrome.exe`), actualiza la variable `CHROME_PATH` en `selenium_tests/tests_votos.py` con la ruta correcta de tu instalación.
- El script incluye selectores y estrategias de búsqueda resilientes, pero puede que necesites ajustar selectores concretos según la versión del sitio.
- Si el flujo de login o la estructura de la página cambia, abre la página en tu navegador, inspecciona los selectores y actualiza las constantes en el script.
