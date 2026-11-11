package ape6.estadistica;

/** Cálculo numérico de valores p sin bibliotecas estadísticas externas. */
public final class Distribuciones {
    private static final double TOLERANCIA = 1e-14;
    private static final int MAX_ITERACIONES = 10000;
    private static final double[] LANCZOS = {
        0.99999999999980993, 676.5203681218851, -1259.1392167224028,
        771.32342877765313, -176.6150291621406, 12.507343278686905,
        -0.13857109526572012, 9.984369578019572e-6, 1.5056327351493116e-7
    };

    private Distribuciones() {}

    private static double logGamma(double valor) {
        if (valor < 0.5) {
            return Math.log(Math.PI) - Math.log(Math.sin(Math.PI * valor)) - logGamma(1 - valor);
        }
        double z = valor - 1;
        double suma = LANCZOS[0];
        for (int indice = 1; indice < LANCZOS.length; indice++) {
            suma += LANCZOS[indice] / (z + indice);
        }
        double t = z + 7.5;
        return 0.5 * Math.log(2 * Math.PI) + (z + 0.5) * Math.log(t) - t + Math.log(suma);
    }

    public static double gammaSuperiorRegularizada(double a, double x) {
        if (a <= 0 || x < 0) throw new IllegalArgumentException("Parámetros gamma inválidos");
        if (x == 0) return 1.0;
        double factor = Math.exp(-x + a * Math.log(x) - logGamma(a));
        if (x < a + 1) {
            double termino = 1 / a;
            double suma = termino;
            for (int indice = 1; indice <= MAX_ITERACIONES; indice++) {
                termino *= x / (a + indice);
                suma += termino;
                if (Math.abs(termino) < Math.abs(suma) * TOLERANCIA) {
                    return limitar(1 - suma * factor);
                }
            }
        } else {
            double minimo = 1e-300;
            double b = x + 1 - a;
            double c = 1 / minimo;
            double d = 1 / (Math.abs(b) > minimo ? b : minimo);
            double h = d;
            for (int indice = 1; indice <= MAX_ITERACIONES; indice++) {
                double an = -indice * (indice - a);
                b += 2;
                d = an * d + b;
                if (Math.abs(d) < minimo) d = minimo;
                c = b + an / c;
                if (Math.abs(c) < minimo) c = minimo;
                d = 1 / d;
                double cambio = d * c;
                h *= cambio;
                if (Math.abs(cambio - 1) < TOLERANCIA) return limitar(factor * h);
            }
        }
        throw new ArithmeticException("No convergió gamma");
    }

    private static double limitar(double valor) {
        return Math.max(0, Math.min(1, valor));
    }

    public static double valorPChiCuadrado(double estadistico, int gradosLibertad) {
        return gammaSuperiorRegularizada(gradosLibertad / 2.0, estadistico / 2.0);
    }

    public static double valorPKs(double estadistico, int cantidad) {
        if (estadistico < 0 || estadistico > 1 || cantidad <= 0) {
            throw new IllegalArgumentException("Parámetros KS inválidos");
        }
        if (estadistico == 0) return 1;
        double raiz = Math.sqrt(cantidad);
        double escala = (raiz + 0.12 + 0.11 / raiz) * estadistico;
        double suma = 0;
        if (escala < 1.18) {
            for (int indice = 1; indice <= MAX_ITERACIONES; indice++) {
                double termino = Math.exp(-Math.pow(2 * indice - 1, 2) * Math.PI * Math.PI /
                                          (8 * escala * escala));
                suma += termino;
                if (termino < TOLERANCIA) break;
            }
            return limitar(1 - Math.sqrt(2 * Math.PI) * suma / escala);
        }
        for (int indice = 1; indice <= MAX_ITERACIONES; indice++) {
            double termino = 2 * (indice % 2 == 0 ? -1 : 1) *
                             Math.exp(-2 * indice * indice * escala * escala);
            suma += termino;
            if (Math.abs(termino) < TOLERANCIA) break;
        }
        return limitar(suma);
    }
}
