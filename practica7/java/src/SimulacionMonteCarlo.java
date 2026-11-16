/** Implementa exactamente el método de conteo de puntos dentro del círculo. */
public final class SimulacionMonteCarlo {
    private SimulacionMonteCarlo() { }

    public static Resultado estimarPi(int cantidadPuntos, long semilla) {
        if (cantidadPuntos <= 0) {
            throw new IllegalArgumentException("La cantidad de puntos debe ser positiva");
        }

        GeneradorCongruencial generador = new GeneradorCongruencial(semilla);
        int dentro = 0;
        long inicio = System.nanoTime();

        for (int i = 0; i < cantidadPuntos; i++) {
            double x = generador.siguiente();
            double y = generador.siguiente();
            if (x * x + y * y <= 1.0) {
                dentro++;
            }
        }

        double duracion = (System.nanoTime() - inicio) / 1_000_000_000.0;
        double estimacion = 4.0 * dentro / cantidadPuntos;
        return new Resultado(cantidadPuntos, dentro, estimacion,
                             Math.abs(Math.PI - estimacion), duracion);
    }
}
