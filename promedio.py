"""Calculadora de promedio ponderado y nota necesaria para pasar."""

def promedio_ponderado(materias):
    """materias: lista de (calificacion, creditos)."""
    total = sum(c * cr for c, cr in materias)
    creditos = sum(cr for _, cr in materias)
    return total / creditos if creditos else 0.0

def nota_necesaria(parciales, peso_final, minima=6.0):
    """Nota que necesitas en el final para alcanzar la minima.

    parciales: lista de (calificacion, peso_en_porcentaje).
    peso_final: porcentaje que vale el examen final.
    """
    acumulado = sum(c * p / 100 for c, p in parciales)
    falta = minima - acumulado
    if falta <= 0:
        return 0.0
    return falta * 100 / peso_final

if __name__ == "__main__":
    print("Promedio de ejemplo:", round(promedio_ponderado([(8, 6), (9, 4), (7, 5)]), 2))
    print("Necesitas en el final:", round(nota_necesaria([(7, 30), (8, 30)], 40), 2))
