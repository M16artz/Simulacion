/** Resultado inmutable de una ejecución del experimento. */
public final class Resultado {
    public final int cantidadPuntos;
    public final int puntosDentro;
    public final double piEstimado;
    public final double errorAbsoluto;
    public final double tiempoSegundos;

    public Resultado(int cantidadPuntos, int puntosDentro, double piEstimado,
                     double errorAbsoluto, double tiempoSegundos) {
        this.cantidadPuntos = cantidadPuntos;
        this.puntosDentro = puntosDentro;
        this.piEstimado = piEstimado;
        this.errorAbsoluto = errorAbsoluto;
        this.tiempoSegundos = tiempoSegundos;
    }
}
