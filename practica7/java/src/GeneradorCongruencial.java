/** Generador congruencial lineal con los mismos parámetros de Python. */
public final class GeneradorCongruencial {
    private static final long MULTIPLICADOR = 1_664_525L;
    private static final long INCREMENTO = 1_013_904_223L;
    private static final long MODULO = 4_294_967_296L;
    private long estado;

    public GeneradorCongruencial(long semilla) {
        estado = Math.floorMod(semilla, MODULO);
    }

    public double siguiente() {
        estado = (MULTIPLICADOR * estado + INCREMENTO) % MODULO;
        return (double) estado / MODULO;
    }
}
