"""Genera la estructura basica de un trabajo en formato APA 7 (UAMRA)."""
import sys

def plantilla(titulo, alumno, materia):
    return f"""Universidad Autónoma de San Luis Potosí
Unidad Académica Multidisciplinaria Región Altiplano

{titulo}

{alumno}
{materia}

## Introducción

## Desarrollo

## Conclusión

## Referencias
"""

if __name__ == "__main__":
    titulo = sys.argv[1] if len(sys.argv) > 1 else "Título del trabajo"
    alumno = sys.argv[2] if len(sys.argv) > 2 else "Nombre del alumno"
    materia = sys.argv[3] if len(sys.argv) > 3 else "Materia"
    print(plantilla(titulo, alumno, materia))
