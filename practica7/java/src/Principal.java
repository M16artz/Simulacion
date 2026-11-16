import java.io.IOException;
import java.nio.charset.StandardCharsets;
import java.nio.file.Files;
import java.nio.file.Path;
import java.util.List;
import java.util.Locale;
import java.util.ArrayList;

/** Presenta la tabla y exporta los resultados para su comparación con Python. */
public final class Principal {
    private static final int[] MUESTRAS = {1_000, 10_000, 100_000, 1_000_000};
    private static final long SEMILLA = 12_345L;

    private Principal() { }

    public static void main(String[] args) throws IOException {
        List<String> filas = new ArrayList<>();
        filas.add("N,puntos_dentro,pi_estimado,error_absoluto,tiempo_segundos");
        System.out.println("JAVA: ESTIMACIÓN DE PI POR MONTE CARLO");
        System.out.printf("%10s %15s %15s %14s%n", "N", "PI ESTIMADO", "ERROR", "TIEMPO (s)");

        for (int cantidad : MUESTRAS) {
            Resultado resultado = SimulacionMonteCarlo.estimarPi(cantidad, SEMILLA);
            System.out.printf(Locale.US, "%10d %15.10f %15.10f %14.6f%n",
                    resultado.cantidadPuntos, resultado.piEstimado,
                    resultado.errorAbsoluto, resultado.tiempoSegundos);
            filas.add(String.format(Locale.US, "%d,%d,%.12f,%.12f,%.9f",
                    resultado.cantidadPuntos, resultado.puntosDentro,
                    resultado.piEstimado, resultado.errorAbsoluto, resultado.tiempoSegundos));
        }

        Path salida = Path.of("resultados", "java.csv");
        Files.createDirectories(salida.getParent());
        Files.write(salida, filas, StandardCharsets.UTF_8);
        System.out.println("Resultados guardados en: " + salida);
    }
}
