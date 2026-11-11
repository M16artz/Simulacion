"""Punto de entrada: ejecuta ambas implementaciones y produce resultados."""
import argparse
import subprocess
from pathlib import Path

from analisis.archivos import guardar_secuencia, leer_secuencia, guardar_comparacion
from analisis.periodo import analizar_periodo
from analisis.graficas import graficar
from generador.congruencial import generar, MODULO

RAIZ = Path(__file__).resolve().parent.parent


def ejecutar_java(semilla: int, cantidad: int, ruta_csv: Path) -> None:
    origen = RAIZ / "java" / "src"
    destino = RAIZ / "java" / "bin"
    destino.mkdir(parents=True, exist_ok=True)
    archivos = [str(ruta) for ruta in origen.rglob("*.java")]
    subprocess.run(["javac", "-encoding", "UTF-8", "-d", str(destino), *archivos], check=True)
    subprocess.run(["java", "-cp", str(destino), "ape5.aplicacion.Principal",
                    str(semilla), str(cantidad), str(ruta_csv)], check=True)


def ejecutar(semilla: int, cantidad: int, resultados: Path, graficas: bool) -> None:
    if not 0 <= semilla < MODULO:
        raise ValueError(f"Semilla fuera de rango: 0 a {MODULO - 1}.")
    if cantidad < 20:
        raise ValueError("La cantidad debe ser al menos 20 para la tabla de comparación.")
    resultados.mkdir(parents=True, exist_ok=True)
    datos_python = generar(cantidad, semilla)
    guardar_secuencia(resultados / "python_10000.csv", datos_python)
    ejecutar_java(semilla, cantidad, resultados / "java_10000.csv")
    datos_java = leer_secuencia(resultados / "java_10000.csv")

    diferencias = guardar_comparacion(resultados / "comparacion_10000.csv", datos_python, datos_java)
    guardar_comparacion(resultados / "comparacion_primeras_20.csv", datos_python, datos_java, 20)
    if diferencias:
        raise RuntimeError(f"Se encontraron {diferencias} diferencias. Revisa los parámetros.")
    print(f"Coincidencia: {cantidad} de {cantidad} observaciones; 0 diferencias.")
    print("Primeras 20 observaciones (n, Xn, Un):")
    for indice, estado, valor in datos_python[:20]:
        print(f"{indice:>2} | {estado:>10} | {valor:.12f}")

    otra_semilla = 54_321 if semilla != 54_321 else 12_345
    datos_alternativos = generar(cantidad, otra_semilla)
    guardar_secuencia(resultados / "python_semilla_alternativa.csv", datos_alternativos)
    ejecutar_java(otra_semilla, cantidad, resultados / "java_semilla_alternativa.csv")
    datos_alternativos_java = leer_secuencia(resultados / "java_semilla_alternativa.csv")
    diferencias_alternativas = guardar_comparacion(
        resultados / "comparacion_semilla_alternativa.csv", datos_alternativos, datos_alternativos_java)
    if diferencias_alternativas:
        raise RuntimeError("Python y Java no coinciden con la semilla alternativa.")
    cambios = sum(x[1] != y[1] for x, y in zip(datos_python, datos_alternativos))
    print(f"Semilla alternativa: {otra_semilla}. Valores diferentes entre semillas: {cambios}/{cantidad}.")
    informe = (analizar_periodo() + f"\nSemilla principal: {semilla}\n"
               f"Semilla alternativa: {otra_semilla}\n"
               f"Coincidencias Python/Java: {cantidad}/{cantidad} para ambas semillas.\n"
               f"Valores distintos entre semillas: {cambios}/{cantidad}.\n")
    (resultados / "analisis.txt").write_text(informe, encoding="utf-8")
    print(informe)
    if graficas:
        graficar(datos_python, datos_alternativos, resultados, semilla, otra_semilla)
        print("Gráficas PNG creadas en:", resultados)


def main() -> None:
    analizador = argparse.ArgumentParser(description="APE 5: LCG Python y Java")
    analizador.add_argument("--semilla", type=int, default=12_345)
    analizador.add_argument("--cantidad", type=int, default=10_000)
    analizador.add_argument("--resultados", type=Path, default=RAIZ / "resultados")
    analizador.add_argument("--sin-graficas", action="store_true")
    argumentos = analizador.parse_args()
    ejecutar(argumentos.semilla, argumentos.cantidad, argumentos.resultados, not argumentos.sin_graficas)


if __name__ == "__main__":
    main()
