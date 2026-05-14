# Evaluación de Desempeño: Controlador Go to Goal

## Parte 4: Tabla Comparativa de Resultados

Tras realizar los experimentos con las 5 configuraciones de ganancias propuestas, se obtuvieron las siguientes métricas de desempeño:

| Caso | Kp Lineal | Kp Angular | Tiempo (s) | Error Final | Distancia Recorrida | Oscilaciones |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **A** | 0.2 | 1.0 | 21.78 | 0.0993 | 3.48 | 0 |
| **B** | 0.5 | 2.5 | 8.58 | 0.0994 | 3.47 | 0 |
| **C** | 1.0 | 4.5 | 4.28 | 0.0989 | 3.47 | 0 |
| **D** | 2.0 | 8.0 | 1.99 | 0.0989 | 3.47 | 0 |
| **E** | 4.0 | 15.0 | 1.60 | 0.0623 | 3.54 | 13 |

---

## Parte 5: Visualización y Análisis Experimental

En esta sección se presentan las gráficas obtenidas mediante **rqt_plot**. Se analizó el comportamiento de la posición (x, y) y las velocidades (lineal y angular).

### Evidencia de los Experimentos

#### Caso A: Ganancias Mínimas (Sistema Sobreamortiguado)
![Gráfica Caso A](grafica_caso_A.png)
*Se observa una respuesta extremadamente lenta con velocidades lineales muy bajas.*

#### Caso B y C: Incremento de Ganancias
![Gráfica Caso B](grafica_caso_B.png)
![Gráfica Caso C](grafica_caso_C.png)

#### Caso D: Configuración Óptima
![Gráfica Caso D](grafica_caso_D.png)
*Punto de equilibrio ideal: máxima rapidez sin presentar oscilaciones.*

#### Caso E: Ganancias Críticas (Sistema Inestable)
![Gráfica Caso E](grafica_caso_E.png)
*Se observan 13 oscilaciones violentas en la velocidad angular y un ligero "overshoot" en la posición.*

---

## Parte 6: Análisis de Ingeniería

### Identify
1. **¿Cuáles son los objetivos principales del controlador?** Llevar al robot desde una posición inicial hasta una coordenada (x, y) con una orientación final específica, minimizando el tiempo de llegada y el error de estado estable.
2. **¿Qué restricciones de diseño identificaste?** Límites de velocidad máxima del simulador, la zona muerta de error (0.1m) para evitar oscilaciones infinitas, y la estabilidad mecánica.

### Analyze
3. **¿Cómo afectan las ganancias al desempeño?** Las ganancias determinan la agresividad del sistema. Ganancias bajas resultan en sistemas lentos (Caso A). Ganancias muy altas inducen inestabilidad y oscilaciones (Caso E).
4. **¿Qué métricas fueron más importantes?** El **Tiempo de llegada** y el **Número de Oscilaciones**.

### Develop Solutions
5. **¿Qué estrategia utilizaste?** Un controlador proporcional de dos etapas: traslación hacia el punto y rotación final para ajustar el ángulo.
6. **¿Qué combinación produjo el mejor resultado?** El **Caso D** (2.0 lineal, 8.0 angular), por ser el más veloz sin oscilar.

### Evaluate Solutions
7. **¿Qué controlador tuvo mejor desempeño?** El Caso D, por ser el punto de equilibrio óptimo entre rapidez y estabilidad.
8. **¿Qué trade-offs observaste?** El compromiso entre rapidez y estabilidad: ganar 0.39s (Caso E vs D) costó sacrificar la estabilidad con 13 oscilaciones.

### Sustainability
9. **¿Por qué minimizar oscilaciones es importante en robots reales?** Reduce el consumo de energía y evita el estrés mecánico innecesario, prolongando la vida del robot.
10. **Impacto en eficiencia:**
   - **Consumo energético:** Menos oscilaciones equivalen a un uso de batería más eficiente.
   - **Desgaste mecánico:** Evita daños en engranajes por cambios bruscos de dirección.
   - **Seguridad:** Un robot estable es predecible y seguro para operar cerca de personas.
   - **Sostenibilidad:** Optimizar movimientos reduce el mantenimiento y el desperdicio energético.
