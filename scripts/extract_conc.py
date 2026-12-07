#!/usr/bin/env python3
"""Extrae la hoja Conc de un xlsx a datos.json para el dashboard de Trazabilidad.

Uso:
    python3 extract_conc.py <entrada.xlsx> <salida.json>

- Lee solo la hoja Conc (o la primera hoja si no existe).
- Quita la fila de encabezado (la que empieza con LOTE) y los renglones vacíos.
- Convierte fechas a ISO (YYYY-MM-DD); números quedan números; texto queda texto.
- Si el JSON de salida ya existe y las filas no cambiaron, NO lo reescribe
  (así el Action solo hace commit cuando hay datos nuevos, y la fecha de
  última actualización no se mueve sin motivo).
"""
import datetime
import json
import sys

import openpyxl


def conv(v):
    if v is None:
        return None
    if isinstance(v, bool):
        return None
    if isinstance(v, datetime.time):
        return v.strftime("%H:%M:%S")
    if isinstance(v, (datetime.datetime, datetime.date)):
        return v.strftime("%Y-%m-%d")
    if isinstance(v, (int, float)):
        return v
    return v


def main():
    src, dst = sys.argv[1], sys.argv[2]
    wb = openpyxl.load_workbook(src, data_only=True, read_only=True)
    name = "Conc" if "Conc" in wb.sheetnames else wb.sheetnames[0]
    ws = wb[name]

    rows = []
    header_done = False
    for row in ws.iter_rows(values_only=True):
        vals = [conv(v) for v in row]
        if not header_done:
            if vals and str(vals[0] or "").strip().upper() == "LOTE":
                header_done = True
                continue
            header_done = True
        if all(v is None for v in vals):
            continue
        # quita los nulls del final para que el JSON pese menos
        while vals and vals[-1] is None:
            vals.pop()
        if vals:
            rows.append(vals)

    # si nada cambió, no tocar el archivo (el commit solo ocurre con datos nuevos)
    try:
        with open(dst, "r", encoding="utf-8") as f:
            old = json.load(f)
        if old.get("rows") == rows:
            print(f"sin cambios: {len(rows)} renglones, {dst} queda igual")
            return 0
    except (OSError, ValueError, AttributeError):
        pass

    out = {
        "generated_at": datetime.datetime.now(datetime.timezone.utc)
        .isoformat()
        .replace("+00:00", "Z"),
        "source": "Conc",
        "rows": rows,
    }
    with open(dst, "w", encoding="utf-8") as f:
        json.dump(out, f, ensure_ascii=False, separators=(",", ":"))
    print(f"escritos {len(rows)} renglones en {dst}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
