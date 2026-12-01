# Dashboard: Reporte Trazabilidad — VegXpress

Página interactiva (un solo archivo `index.html`) que replica el dashboard de la hoja
"Trazabilidad" del Excel, sin fórmulas ni vínculos externos: todo se calcula en la página.

En vivo: https://joshua280700-creator.github.io/trazabilidad-vegxpress/

## Fuente de datos

- Base de datos: hoja **Conc** del archivo `Trazabilidad_copia_para_pasar_a_html.xlsx`
  (foto al 1 dic 2026). Lleva 3,214 lotes embebidos en el HTML como JSON.
- El buscador es el **folio grande** (como la celda V1 del Excel): al cambiar el lote,
  todo el dashboard se recalcula desde Conc.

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
  con su pick up y sus cajas PT. Si en la copia no hay renglones de uso para ese
  folio, se muestra el cliente del recibo (columna Cliente del renglón LOTE).
  Ejemplo: el 7323 tiene 3 usos (HEB, BLNY, HEB); el 7401 no tiene renglones
  de uso en esta copia y muestra COMBS (cliente del recibo).
- Certificado: el de la columna CERTIFICADO de Conc; varía entre C y N según el lote
  (7401: N, 7323: C).

## Regla del semáforo (según la diferencia)

- **Rojo**: diferencia negativa — nos excedimos de lo que llegó en descargas.
- **Amarillo**: diferencia mayor a 200 — nos quedamos cortos.
- **Verde**: diferencia entre 0 y 200 — todo quedó bien en registros y producción.
- Nota: el límite verde de 200 está por confirmarse con el equipo; se evalúa
  cambiarlo al 10% del total de kilos recibidos, y hay un rango permitido
  de negativo de hasta -80.

## Detalles conocidos del archivo

- Las celdas de defectos (Quebrado, Picado, etc.) muestran #REF! en el Excel
  (las columnas se borraron de Conc). El panel de defectos se quitó del dashboard.
- El lote 7423 de la captura de ejemplo no tiene renglones de uso en la copia
  enviada (el archivo vivo es más reciente); aparecerán al actualizar la base.

## Actualizar la base

Cuando llegue la base Conc actualizada, se regenera el `index.html`
con los lotes nuevos y se vuelve a publicar. Nada más cambia.
