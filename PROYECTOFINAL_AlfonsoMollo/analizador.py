import os
import sys
import numpy as np
import pandas as pd


# -----------------------------
# FUNCIÓN: Solicitar ruta
# -----------------------------
def solicitar_ruta():
    ruta = input("Ingrese la ruta del archivo 'nota_finales.txt': ").strip()
    return ruta


# -----------------------------
# FUNCIÓN: Cargar datos
# -----------------------------
def cargar_datos(ruta: str) -> pd.DataFrame:
    if not os.path.exists(ruta):
        raise FileNotFoundError(f"El archivo no existe: {ruta}")
    try:
        df = pd.read_csv(ruta, sep="|", engine="python")
    except Exception as e:
        raise ValueError(f"No se pudo leer el archivo: {e}")
    return df


# -----------------------------
# FUNCIÓN: Calcular promedios por alumno
# -----------------------------
def calcular_promedio_por_alumno(df):
    notas_cols = ["Nota_1", "Nota_2", "Nota_3"]

    # convertir a numérico
    df[notas_cols] = df[notas_cols].apply(pd.to_numeric, errors='coerce')

    # promedio por fila (por asignatura)
    df["Promedio_Asignatura"] = df[notas_cols].mean(axis=1)

    # agrupar por alumno
    promedio_alumno = df.groupby("Alumno")["Promedio_Asignatura"].mean()

    return promedio_alumno


# -----------------------------
# FUNCIÓN: Calcular promedios por asignatura
# -----------------------------
def calcular_promedio_por_asignatura(df):
    notas_cols = ["Nota_1", "Nota_2", "Nota_3"]
    df[notas_cols] = df[notas_cols].apply(pd.to_numeric, errors='coerce')
    df["Promedio_Asignatura"] = df[notas_cols].mean(axis=1)

    promedio_asig = df.groupby("Asignatura")["Promedio_Asignatura"].mean()
    return promedio_asig


# -----------------------------
# FUNCIÓN: Métricas globales
# -----------------------------
def calcular_metricas(promedios):
    valid = promedios.dropna()
    return {
        "media": valid.mean(),
        "max": valid.max(),
        "min": valid.min()
    }


# -----------------------------
# FUNCIÓN: Identificar valores clave
# -----------------------------
def identificar_claves(promedios_alumno, promedios_asignatura):
    # mejor alumno
    mejor_alumno = promedios_alumno.idxmax()
    mejor_alumno_prom = promedios_alumno.max()

    # mejor asignatura
    mejor_asignatura = promedios_asignatura.idxmax()
    mejor_asignatura_prom = promedios_asignatura.max()

    return {
        "mejor_alumno": (mejor_alumno, mejor_alumno_prom),
        "mejor_asignatura": (mejor_asignatura, mejor_asignatura_prom)
    }


# -----------------------------
# FUNCIÓN: Imprimir Reporte
# -----------------------------
def imprimir_reporte(df, prom_alumno, prom_asig, metricas, claves):
    print("\n" + "=" * 60)
    print("REPORTE FINAL - nota_finales")
    print("=" * 60)

    print("\n>>> MÉTRICAS GENERALES DE PROMEDIOS DE ALUMNOS")
    print(f"Media general: {metricas['media']:.2f}")
    print(f"Máximo promedio: {metricas['max']:.2f}")
    print(f"Mínimo promedio: {metricas['min']:.2f}")

    print("\n>>> MEJOR ALUMNO")
    print(f"Alumno: {claves['mejor_alumno'][0]}")
    print(f"Promedio: {claves['mejor_alumno'][1]:.2f}")

    print("\n>>> MEJOR ASIGNATURA")
    print(f"Asignatura: {claves['mejor_asignatura'][0]}")
    print(f"Promedio: {claves['mejor_asignatura'][1]:.2f}")

    print("\n>>> PROMEDIOS POR ALUMNO")
    print(prom_alumno.to_string())

    print("\n>>> PROMEDIOS POR ASIGNATURA")
    print(prom_asig.to_string())

    print("\n" + "=" * 60)


# -----------------------------
# PROGRAMA PRINCIPAL
# -----------------------------
def main():
    print("=== Analizador de nota_finales ===")
    ruta = solicitar_ruta()

    try:
        df = cargar_datos(ruta)
    except Exception as e:
        print(f"Error: {e}")
        sys.exit(1)

    # cálculos
    promedios_alumno = calcular_promedio_por_alumno(df)
    promedios_asignatura = calcular_promedio_por_asignatura(df)
    metricas = calcular_metricas(promedios_alumno)
    claves = identificar_claves(promedios_alumno, promedios_asignatura)

    # imprimir resultados
    imprimir_reporte(df, promedios_alumno, promedios_asignatura, metricas, claves)


if __name__ == "__main__":
    main()
