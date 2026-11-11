package ape5.generador;

/** Implementa el LCG con aritmética entera de 64 bits para evitar desbordamiento. */
public final class GeneradorCongruencial {
    public static final long MULTIPLICADOR = 1_664_525L;
    public static final long INCREMENTO = 1_013_904_223L;
    public static final long MODULO = 4_294_967_296L;

    private long estado;

    public GeneradorCongruencial(long semilla) {
        if (semilla < 0 || semilla >= MODULO) {
            throw new IllegalArgumentException("La semilla debe estar entre 0 y " + (MODULO - 1));
        }
        estado = semilla;
    }

    public long siguienteEstado() {
        estado = (MULTIPLICADOR * estado + INCREMENTO) % MODULO;
        return estado;
    }

    public double normalizar(long valor) {
        return (double) valor / MODULO;
    }
}
