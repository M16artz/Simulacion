package ape6.generador;

import java.util.ArrayList;
import java.util.List;

public final class GeneradorCongruencial {
    public record Numero(long estado, double normalizado) {}
    private static final long MULTIPLICADOR = 1664525L;
    private static final long INCREMENTO = 1013904223L;
    private static final long MODULO = 1L << 32;

    private GeneradorCongruencial() {}

    public static List<Numero> generar(int cantidad, long semilla) {
        if (cantidad <= 0 || semilla < 0 || semilla >= MODULO) {
            throw new IllegalArgumentException("Cantidad o semilla inválidas");
        }
        List<Numero> numeros = new ArrayList<>(cantidad);
        long estado = semilla;
        for (int indice = 0; indice < cantidad; indice++) {
            estado = (MULTIPLICADOR * estado + INCREMENTO) % MODULO;
            numeros.add(new Numero(estado, (double) estado / MODULO));
        }
        return numeros;
    }
}
