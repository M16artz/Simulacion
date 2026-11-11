package ape5.analisis;

import ape5.generador.GeneradorCongruencial;
import java.io.BufferedWriter;
import java.io.IOException;
import java.nio.charset.StandardCharsets;
import java.nio.file.Files;
import java.nio.file.Path;
import java.util.Locale;

/** Guarda las observaciones en el mismo formato que Python. */
public final class ExportadorCsv {
    private ExportadorCsv() { }

    public static void guardar(long semilla, int cantidad, Path destino) throws IOException {
        Path carpeta = destino.toAbsolutePath().getParent();
        if (carpeta != null) {
            Files.createDirectories(carpeta);
        }
        GeneradorCongruencial generador = new GeneradorCongruencial(semilla);
        try (BufferedWriter escritor = Files.newBufferedWriter(destino, StandardCharsets.UTF_8)) {
            escritor.write("indice,estado,normalizado");
            escritor.newLine();
            for (int indice = 1; indice <= cantidad; indice++) {
                long estado = generador.siguienteEstado();
                double valor = generador.normalizar(estado);
                escritor.write(String.format(Locale.ROOT, "%d,%d,%.12f", indice, estado, valor));
                escritor.newLine();
            }
        }
    }
}
