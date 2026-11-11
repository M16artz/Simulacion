package ape6.estadistica;

import java.util.ArrayList;
import java.util.Collections;
import java.util.List;

public final class PruebasUniformidad {
    public record ResultadoChi(int[] observadas, double esperada,
                               double estadistico, int gradosLibertad, double valorP) {}
    public record ResultadoKs(double dPositivo, double dNegativo, double estadistico, double valorP) {}

    private PruebasUniformidad() {}

    public static ResultadoChi chiCuadrado(List<Double> numeros, int intervalos) {
        if (numeros.isEmpty() || intervalos < 2) throw new IllegalArgumentException("Datos o k inválidos");
        int[] observadas = new int[intervalos];
        for (double numero : numeros) {
            if (!(numero >= 0 && numero < 1)) throw new IllegalArgumentException("Fuera de [0,1)");
            observadas[Math.min((int) (numero * intervalos), intervalos - 1)]++;
        }
        double esperada = (double) numeros.size() / intervalos;
        double estadistico = 0;
        for (int observado : observadas) {
            estadistico += Math.pow(observado - esperada, 2) / esperada;
        }
        int gl = intervalos - 1;
        return new ResultadoChi(observadas, esperada, estadistico, gl,
                                Distribuciones.valorPChiCuadrado(estadistico, gl));
    }

    public static ResultadoKs kolmogorovSmirnov(List<Double> numeros) {
        if (numeros.isEmpty()) throw new IllegalArgumentException("Muestra vacía");
        List<Double> ordenados = new ArrayList<>(numeros);
        Collections.sort(ordenados);
        int cantidad = ordenados.size();
        double positivo = 0;
        double negativo = 0;
        for (int indice = 0; indice < cantidad; indice++) {
            double numero = ordenados.get(indice);
            if (!(numero >= 0 && numero < 1)) throw new IllegalArgumentException("Fuera de [0,1)");
            positivo = Math.max(positivo, (indice + 1.0) / cantidad - numero);
            negativo = Math.max(negativo, numero - (double) indice / cantidad);
        }
        double estadistico = Math.max(positivo, negativo);
        return new ResultadoKs(positivo, negativo, estadistico,
                               Distribuciones.valorPKs(estadistico, cantidad));
    }

    public static String decidir(double valorP, double alfa) {
        return valorP >= alfa ? "No se rechaza H0" : "Se rechaza H0";
    }
}
