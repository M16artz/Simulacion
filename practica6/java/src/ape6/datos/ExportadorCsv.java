package ape6.datos;

import ape6.generador.GeneradorCongruencial.Numero;
import java.io.BufferedWriter;
import java.io.IOException;
import java.nio.file.Files;
import java.nio.file.Path;
import java.util.List;

public final class ExportadorCsv {
    private ExportadorCsv() {}

    public static void guardar(Path ruta, List<Numero> secuencia) throws IOException {
        Path carpeta = ruta.toAbsolutePath().getParent();
        Files.createDirectories(carpeta);
        try (BufferedWriter escritor = Files.newBufferedWriter(ruta)) {
            escritor.write("numero,estado,normalizado\n");
            for (int indice = 0; indice < secuencia.size(); indice++) {
                Numero numero = secuencia.get(indice);
                escritor.write((indice + 1) + "," + numero.estado() + "," +
                                Double.toString(numero.normalizado()) + "\n");
            }
        }
    }
}
