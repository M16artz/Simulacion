package ape5.aplicacion;

import ape5.analisis.ExportadorCsv;
import java.nio.file.Path;

/** Punto de entrada independiente del programa Java. */
public final class Principal {
    private Principal() { }

    public static void main(String[] argumentos) {
        try {
            long semilla = argumentos.length > 0 ? Long.parseLong(argumentos[0]) : 12_345L;
            int cantidad = argumentos.length > 1 ? Integer.parseInt(argumentos[1]) : 10_000;
            Path destino = Path.of(argumentos.length > 2 ? argumentos[2] : "resultados/java_10000.csv");
            if (cantidad < 1) {
                throw new IllegalArgumentException("La cantidad debe ser mayor que cero.");
            }
            ExportadorCsv.guardar(semilla, cantidad, destino);
            System.out.println("Java: " + cantidad + " observaciones guardadas en " + destino);
        } catch (Exception error) {
            System.err.println("Error: " + error.getMessage());
            System.exit(1);
        }
    }
}
