# Evaluación de Desempeño: Controlador Go to Goal en ROS 2

## Parte 4: Tabla Comparativa de Resultados

Tras realizar los experimentos con las 5 configuraciones de ganancias propuestas, se obtuvieron las siguientes métricas de desempeño:

| Caso | $k_p$ Lineal | $k_p$ Angular | Tiempo (s) | Error Final | Distancia Recorrida | Oscilaciones |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **A** | 0.2 | 1.0 | 21.78 | 0.0993 | 3.48 | 0 |
| **B** | 0.5 | 2.5 | 8.58 | 0.0994 | 3.47 | 0 |
| **C** | 1.0 | 4.5 | 4.28 | 0.0989 | 3.47 | 0 |
| **D** | 2.0 | 8.0 | 1.99 | 0.0989 | 3.47 | 0 |
| **E** | 4.0 | 15.0 | 1.60 | 0.0623 | 3.54 | 13 |

---

## Parte 5: Visualización y Análisis Experimental

En esta sección se presentan las gráficas obtenidas mediante **rqt_plot**. Se analizó el comportamiento de la posición ($x, y$) y las velocidades ($	ext{linear } x, 	ext{angular } z$).

### Análisis de los Casos Estables (A, B, C, D)
En los primeros cuatro casos, el sistema presenta un comportamiento **críticamente amortiguado** o **sobreamortiguado**. 
- **Error de distancia:** Las señales de posición convergen de manera asintótica hacia el valor objetivo (8.0) sin sobrepasarlo.
- **Velocidades:** La velocidad lineal inicia en su punto máximo y decae suavemente, evitando cambios bruscos de dirección.

### Análisis del Caso Inestable (E)
El Caso E demuestra los límites físicos del controlador:
- **Oscilaciones:** Con una ganancia angular de 15.0, el robot presenta 13 oscilaciones. En la gráfica se observa cómo la señal de velocidad angular oscila violentamente entre valores positivos y negativos.
- **Overshoot:** El robot sobrepasa la meta constantemente, lo que incrementa la distancia recorrida a 3.54m (en comparación con los 3.47m de los casos ideales).

---

## Parte 6: Análisis de Ingeniería

### Identify
1. **¿Cuáles son los objetivos principales del controlador?** Llevar al robot desde una posición inicial hasta una coordenada $(x, y)$ con una orientación final $	heta$ específica, minimizando el tiempo de llegada y el error de estado estable.
2. **¿Qué restricciones de diseño identificaste?** Límites de velocidad máxima permitidos por el simulador, la zona muerta de error (0.1m) para evitar que el robot intente corregir distancias microscópicas infinitamente, y la estabilidad mecánica del sistema.

### Analyze
3. **¿Cómo afectan las ganancias del controlador al desempeño?** Las ganancias actúan como el "brío" del sistema. Ganancias bajas resultan en sistemas lentos pero muy estables (Caso A). Ganancias altas reducen drásticamente el tiempo de respuesta pero inducen oscilaciones e inestabilidad si superan los límites del sistema (Caso E).
4. **¿Qué métricas fueron más importantes para evaluar el sistema?** El **Tiempo de llegada** para medir eficiencia y el **Número de Oscilaciones** para medir la calidad del movimiento y la estabilidad.

### Develop Solutions
5. **¿Qué estrategia utilizaste para mejorar el controlador?** Se implementó una lógica de control proporcional de dos etapas: una fase de traslación hacia el punto y una fase de rotación pura en el sitio para ajustar el ángulo final $	heta$.
6. **¿Qué combinación de ganancias produjo el mejor resultado?** El **Caso D** ($k_p\_linear=2.0, k_p\_angular=8.0$), ya que logró el tiempo más bajo (menos de 2 segundos) manteniendo cero oscilaciones.

### Evaluate Solutions
7. **¿Qué controlador tuvo mejor desempeño y por qué?** El del Caso D. Es el punto de equilibrio óptimo: es el más rápido de todos los casos que no presentan inestabilidad ni overshoot.
8. **¿Qué trade-offs observaste entre rapidez y estabilidad?** Se observó un compromiso directo: para ganar velocidad, se debe aumentar la ganancia, lo cual acerca al sistema al borde de la inestabilidad. Pasar de 1.99s a 1.60s implicó sacrificar la estabilidad total (de 0 a 13 oscilaciones).

### Sustainability
9. **¿Por qué minimizar oscilaciones y trayectorias innecesarias puede ser importante en robots reales?** En el mundo real, cada movimiento innecesario consume energía de la batería y genera fricción en los componentes mecánicos, reduciendo la vida útil del robot.
10. **¿Cómo impacta la eficiencia de movimiento en:**
   - **Consumo energético:** Menos oscilaciones significan un flujo de corriente más constante y menor consumo total.
   - **Desgaste mecánico:** Evita el estrés en los engranajes y servomotores causado por cambios de giro repentinos.
   - **Seguridad:** Un robot estable es predecible; un robot que oscila (como el Caso E) puede golpear objetos o personas a su alrededor.
   - **Sostenibilidad:** Movimientos óptimos reducen la necesidad de mantenimiento correctivo y el desperdicio de energía, haciendo la operación más sustentable a largo plazo.
