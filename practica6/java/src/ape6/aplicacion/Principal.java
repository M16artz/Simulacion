package ape6.aplicacion;

import ape6.datos.ExportadorCsv;
import ape6.estadistica.PruebasUniformidad;
import ape6.generador.GeneradorCongruencial;
import java.nio.file.Path;
import java.util.List;

public final class Principal {
    private Principal() {}

    public static void main(String[] argumentos) throws Exception {
        int cantidad = argumentos.length > 0 ? Integer.parseInt(argumentos[0]) : 10000;
        long semilla = argumentos.length > 1 ? Long.parseLong(argumentos[1]) : 12345;
        Path ruta = Path.of(argumentos.length > 2 ? argumentos[2] : "resultados/secuencia_java.csv");
        var secuencia = GeneradorCongruencial.generar(cantidad, semilla);
        ExportadorCsv.guardar(ruta, secuencia);
        List<Double> valores = secuencia.stream().map(GeneradorCongruencial.Numero::normalizado).toList();
        var chi = PruebasUniformidad.chiCuadrado(valores, 10);
        var ks = PruebasUniformidad.kolmogorovSmirnov(valores);
        System.out.printf("Muestra: %d; semilla: %d; alfa: 0.05%n", cantidad, semilla);
        System.out.printf("Chi-cuadrado: estadístico=%.10f; gl=%d; p=%.10g; %s%n",
                chi.estadistico(), chi.gradosLibertad(), chi.valorP(),
                PruebasUniformidad.decidir(chi.valorP(), 0.05));
        System.out.printf("KS: D+=%.10f; D-=%.10f; D=%.10f; p aproximado=%.10g; %s%n",
                ks.dPositivo(), ks.dNegativo(), ks.estadistico(), ks.valorP(),
                PruebasUniformidad.decidir(ks.valorP(), 0.05));
    }
}
