from dominio.aceptacion_rechazo import Resultado


def mostrar_resultados(resultados: list[Resultado]) -> None:
    print(f"M = {resultados[0].constante}; eficiencia teorica = {100/resultados[0].constante:.2f}%")
    print(f"{'N':>8} {'Aceptados':>12} {'Rechazados':>12} {'Eficiencia (%)':>16}")
    for resultado in resultados:
        print(f"{len(resultado.candidatos):8d} {resultado.cantidad_aceptados:12d} "
              f"{resultado.cantidad_rechazados:12d} {resultado.eficiencia:16.2f}")
