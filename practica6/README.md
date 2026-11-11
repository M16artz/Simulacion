# APE 6 — Validación estadística de números pseudoaleatorios

Implementación en Python y Java de la práctica 06, asignatura Simulación, UNL.

## Requisitos
- Python 3.10+ (matplotlib para gráficas)
- Java JDK 17+
- No se utiliza SciPy, `random`, generadores automáticos ni librerías de pruebas estadísticas.

## Organización
- `generador/`: algoritmo congruencial lineal.
- `estadistica/`: cálculo explícito de Chi-cuadrado, KS y valores p.
- `datos/`: exportación/lectura CSV.
- `visualizacion/`: gráficas de frecuencias y funciones acumuladas.
- `aplicacion/` y `principal.py`: ejecución.
- `pruebas/`: comprobaciones unitarias.

## Ejecutar (desde raíz de APE6_Validacion)
```bash
python -m pip install matplotlib
mkdir -p java/bin
javac -d java/bin $(find java/src -name '*.java')
java -cp java/bin ape6.aplicacion.Principal 10000 12345 resultados/secuencia_java.csv
python python/principal.py --cantidad 10000 --semilla 12345 --java resultados/secuencia_java.csv
python -m unittest discover -s python/pruebas -v
```

En Windows PowerShell (compilación sin `find`):
```powershell
New-Item -ItemType Directory -Force java/bin | Out-Null
$fuentes = Get-ChildItem java/src -Recurse -Filter *.java | ForEach-Object FullName
javac -d java/bin $fuentes
java -cp java/bin ape6.aplicacion.Principal 10000 12345 resultados/secuencia_java.csv
python python/principal.py --java resultados/secuencia_java.csv
```

Para cambiar la semilla, ejecutar **ambos** programas con la misma nueva semilla y rutas de salida distintas.

## Fórmulas utilizadas
- `X(n+1) = (a X(n) + c) mod m`, `U(n) = X(n)/m`
- Parámetros tomados de APE 5: a=1664525, c=1013904223, m=2^32, semilla=12345.
- `E_i=n/k`, `chi²=Σ (O_i-E_i)²/E_i`, `gl=k-1`, `k=10`.
- `D+=max_i(i/n - U_(i))`, `D-=max_i(U_(i)-(i-1)/n)`, `D=max(D+,D-)`.
- `p_chi = Q(gl/2,chi²/2)`: función gamma superior regularizada calculada por serie / fracción continua.
- `p_KS ≈ 2Σ(-1)^(j-1) exp(-2j²λ²)`, `λ=(√n+0.12+0.11/√n)D` (aproximación asintótica con corrección finita; no valor p exacto). Para λ pequeña se evalúa la serie complementaria equivalente.
- H0: distribución uniforme [0,1]. Si p>=0.05 no se rechaza H0; si p<0.05 se rechaza H0.

## Alcance y nota sobre la guía
La guía pide 10 000 valores y comparar otras configuraciones. Se incluyen semilla 54321 y tamaños 1 000, 10 000, 100 000 y 1 000 000 (para los dos últimos ejecutar bajo demanda). La tabla de la página 6 contiene «π estimado» y «Error», conceptos no definidos en ninguna actividad ni fórmula de esta práctica; no se implementan ni se inventa un método de Monte Carlo ajeno al procedimiento. Se presentan en cambio los estadísticos y valores p de las pruebas que sí se solicitan.

## Interpretación y preguntas de control
1. **Hipótesis nula:** proposición a contrastar: las observaciones tienen distribución U(0,1).
2. **Valor p:** probabilidad, bajo H0, de obtener un resultado al menos tan extremo como el observado.
3. **Rechazar H0:** evidencias estadísticas incompatibles con uniformidad al nivel α fijado.
4. **Chi-cuadrado frente a KS:** Chi agrupa en diez intervalos y compara frecuencias; KS mide distancia máxima entre funciones de distribución acumulada.
5. **Por qué no demuestra aleatoriedad verdadera:** superar estas pruebas no garantiza independencia, impredecibilidad ni aleatoriedad; el LCG es determinista.
