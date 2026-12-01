# Dashboard: Reporte Trazabilidad — VegXpress

Página interactiva (un solo archivo `index.html`) que replica el dashboard de la hoja
"Trazabilidad" del Excel, sin fórmulas ni vínculos externos.

En vivo: https://joshua280700-creator.github.io/trazabilidad-vegxpress/

## De dónde sale la información

La página **no trae los datos adentro**. La base se sube desde la propia página:
se elige el archivo Excel de trazabilidad (se lee solo la hoja **Conc**) o un CSV
de esa hoja, y el dashboard se arma al momento en el navegador. La base queda
guardada en ese navegador (localStorage), así que la próxima vez abre directo;
en otro dispositivo hay que subirla una vez. Para actualizarla: botón
"Cambiar base" y se sube el archivo nuevo. Nada de los datos vive en el código.

## Cómo se calcula cada dato (igual que el Excel)

- Proveedor, certificado, fecha de recibo, calidad inicial/final:
  se buscan por LOTE (columna A de Conc).
- Producto, 2DA, HOSCO, MERMA, PT, total original y Kg recibidos:
  se buscan por FOLIO (columna N de Conc).
- Disposiciones: suma de CANTIDAD del histórico donde FOLIO = lote.
- Última fecha en planta: fecha máxima del histórico y de la columna AA para ese lote.
- Días de almacenaje: última fecha − fecha de recibo.
- Diferencia: Kg recibidos − (Total original + Disposiciones).
  El inventario actual se toma como 0 Kg (en el Excel sale del archivo de inventarios,
  no de Conc).
- Clientes (Empresa - Pick up): **todos** los clientes donde se usó el folio,
  es decir, todos los renglones de Conc donde Lote (columna AB) = folio,
  con su pick up y sus cajas PT. Si no hay renglones de uso para ese folio,
  se muestra el cliente del recibo (columna Cliente del renglón LOTE).
- Certificado: el de la columna CERTIFICADO de Conc; varía entre C y N según el lote.

## Regla del semáforo (según la diferencia)

- **Rojo**: diferencia negativa — nos excedimos de lo que llegó en descargas.
- **Amarillo**: diferencia mayor a 200 — nos quedamos cortos.
- **Verde**: diferencia entre 0 y 200 — todo quedó bien en registros y producción.
- Nota: el límite verde de 200 está por confirmarse con el equipo; se evalúa
  cambiarlo al 10% del total de kilos recibidos, y hay un rango permitido
  de negativo de hasta -80.

## Detalles conocidos

- Las celdas de defectos (Quebrado, Picado, etc.) muestran #REF! en el Excel
  (las columnas se borraron de Conc). El panel de defectos se quitó del dashboard.
- El buscador es el **folio grande** (como la celda V1 del Excel).
- Alternativa a futuro: conectar un Google Sheets que se alimente del Excel para
  que la página lea la base de ahí; por ahora se sube el archivo por la página
  porque es más simple y no depende de otra cuenta ni de permisos.
