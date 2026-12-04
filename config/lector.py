from openpyxl import load_workbook

COLUMNAS = ["Nombre", "Grado", "Parcial 1", "Parcial 2", "Parcial 3"]


def numero(valor):
    try:
        return float(valor)
    except (TypeError, ValueError):
        return ""


def leer_alumnos(ruta):
    """Busca las columnas por su título en la primera fila de la primera hoja."""
    libro = load_workbook(ruta, read_only=True, data_only=True)
    filas = libro.worksheets[0].iter_rows(values_only=True)
    titulos = [str(t or "").strip() for t in next(filas)]
    posiciones = [titulos.index(c) for c in COLUMNAS]

    alumnos = []
    for fila in filas:
        nombre, grado, p1, p2, p3 = [
            fila[i] if i < len(fila) else None for i in posiciones
        ]
        if nombre:
            alumnos.append(
                [str(nombre), str(grado or ""), numero(p1), numero(p2), numero(p3)]
            )
    libro.close()
    return alumnos
