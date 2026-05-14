[![Review Assignment Due Date](https://classroom.github.com/assets/deadline-readme-button-22041afd0340ce965d47ae6ef1cefeee28c7c493a6346c4f15d667ab976d596c.svg)](https://classroom.github.com/a/qvpdMwXc)
# Lab: Evaluación de desempeño de un controlador Go to Goal en ROS 2

## Objetivo

Analizar el desempeño de un controlador tipo **Go to Goal** en `turtlesim` mediante métricas cuantitativas, comparación de configuraciones y evaluación técnica del comportamiento del sistema.

En esta actividad se utilizará como base el laboratorio previamente desarrollado de **Go to Goal**. A partir de dicho controlador, el estudiante deberá extender el sistema para registrar, visualizar y analizar métricas de desempeño.

---

# Descripción general

En el laboratorio anterior se implementó un controlador tipo **Go to Goal** utilizando `turtlesim`.

En esta actividad NO se evaluará únicamente si la tortuga llega a la meta, sino qué tan buena es la solución implementada.

El objetivo es evaluar el desempeño del controlador utilizando métricas cuantitativas, análisis experimental y comparación entre distintas configuraciones del sistema.

---

# Código base

Utiliza como punto de partida el código desarrollado previamente en el laboratorio:

```text
turtle_go_to_goal.py
```

A partir de dicho código, desarrolla una nueva versión llamada:

```text
turtle_go_to_goal_metrics.py
```

---

# Escenario

Una plataforma robótica móvil debe desplazarse hacia una meta minimizando:

- tiempo de llegada,
- error final,
- oscilaciones,
- distancia recorrida,
- y movimientos innecesarios.

El controlador debe mantener un comportamiento estable y eficiente.

---

# Requerimientos del sistema

El controlador debe:

1. Llevar la tortuga desde cualquier posición inicial hacia una meta fija.
2. Detenerse automáticamente cuando el error sea menor a una tolerancia.
3. Mantener un movimiento estable.
4. Minimizar oscilaciones excesivas.
5. Registrar métricas de desempeño durante la trayectoria.

---

# Restricciones de diseño

Durante el desarrollo del controlador deben considerarse:

- precisión de llegada,
- estabilidad del movimiento,
- eficiencia de trayectoria,
- limitaciones de velocidad,
- comportamiento seguro y suave.
- tiempo para estabilizarse

---

# Meta sugerida

Usa como meta inicial:

```python
x_goal = 8.0
y_goal = 8.0
```

---

# Parte 1: Implementación del controlador con métricas

## Descripción

Implementa un nodo llamado:

```text
turtle_go_to_goal_metrics.py
```

El nodo debe:

1. Suscribirse al tópico `/turtle1/pose`
2. Publicar velocidades en `/turtle1/cmd_vel`
3. Calcular:
   - error de distancia,
   - ángulo deseado,
   - error angular.
4. Aplicar una ley de control proporcional:
   - velocidad lineal proporcional a la distancia,
   - velocidad angular proporcional al error angular.
5. Registrar métricas de desempeño durante la ejecución.

---

# Parte 2: Métricas obligatorias

El sistema debe calcular y mostrar las siguientes métricas:

| Métrica | Descripción |
|---|---|
| Error inicial | Distancia inicial a la meta |
| Error final | Distancia al terminar |
| Tiempo de llegada | Tiempo total hasta alcanzar la meta |
| Distancia recorrida | Longitud aproximada de la trayectoria |
| Error máximo | Mayor error registrado |
| Error promedio | Promedio del error durante la trayectoria |
| Número de oscilaciones | Cambios bruscos de dirección |
| Velocidad máxima | Máxima velocidad aplicada |

---

# Ejemplo de salida esperada

```text
Meta alcanzada.

Métricas de desempeño:
Error inicial: 3.52
Error final: 0.08
Tiempo de llegada: 4.81 s
Distancia recorrida: 4.20
Error máximo: 3.52
Error promedio: 1.35
Oscilaciones detectadas: 2
Velocidad máxima: 2.00
```

---

# Parte 3: Comparación de soluciones

Prueba el controlador con al menos tres configuraciones diferentes


---

# Parte 4: Tabla comparativa

Completa la siguiente tabla en el archivo `analysis.md`.

| Caso | k_linear | k_angular | Tiempo | Error final | Distancia recorrida | Oscilaciones | Observaciones |
|---|---:|---:|---:|---:|---:|---:|---|
| A |  |  |  |  |  |  |  |
| B |  |  |  |  |  |  |  |
| C |  |  |  |  |  |  |  |

---

# Parte 5: Visualización y análisis experimental

Durante los experimentos,deberá registrar y analizar datos del sistema utilizando herramientas compatibles con ROS 2.

Se recomienda utilizar una o más de las siguientes herramientas:

- PlotJuggler
- rosbag
- RViz
- rqt_plot
- Python + matplotlib
- herramientas externas de análisis de datos

---

# Requerimientos de análisis experimental

El estudiante deberá generar y mostrar gráficas o tablas relacionadas con el desempeño del controlador.

Las gráficas o tablas deben incluir al menos:

- Error de distancia vs tiempo
- Velocidad lineal vs tiempo
- Velocidad angular vs tiempo
- Comparación de métricas entre los distintos casos evaluados

---

# Evidencia experimental obligatoria

El archivo `analysis.md` debe incluir:

1. Capturas de gráficas obtenidas durante los experimentos.
2. Tablas comparativas de resultados.
3. Interpretación técnica de las gráficas.
4. Discusión sobre el comportamiento dinámico del sistema.

---

# Ejemplos de análisis esperados

El estudiante puede analizar aspectos como:

- Oscilaciones del controlador
- Tiempo de estabilización
- Rapidez de convergencia
- Efecto de las ganancias del controlador
- Suavidad del movimiento
- Comportamiento estable o inestable

---

# Recomendación

Se recomienda registrar los tópicos relevantes utilizando `rosbag` para posteriormente analizar los datos.

Ejemplo:

```bash
ros2 bag record /turtle1/pose /turtle1/cmd_vel
```

Los datos pueden analizarse posteriormente utilizando:

```text
PlotJuggler
RViz
rqt_plot
Python + matplotlib
```

---

# Parte 6: Análisis de ingeniería

Responde las siguientes preguntas en `analysis.md`.

## Identify

1. ¿Cuáles son los objetivos principales del controlador?
2. ¿Qué restricciones de diseño identificaste?

---

## Analyze

3. ¿Cómo afectan las ganancias del controlador al desempeño?
4. ¿Qué métricas fueron más importantes para evaluar el sistema?

---

## Develop Solutions

5. ¿Qué estrategia utilizaste para mejorar el controlador?
6. ¿Qué combinación de ganancias produjo el mejor resultado?

---

## Evaluate Solutions

7. ¿Qué controlador tuvo mejor desempeño y por qué?
8. ¿Qué trade-offs observaste entre rapidez y estabilidad?

---

## Sustainability

9. ¿Por qué minimizar oscilaciones y trayectorias innecesarias puede ser importante en robots reales?
10. ¿Cómo impacta la eficiencia de movimiento en:
   - consumo energético,
   - desgaste mecánico,
   - seguridad,
   - sostenibilidad?

---

# Entregables

El repositorio debe incluir:

```text
turtle_go_to_goal_metrics.py
analysis.md
```

---

# Instrucciones de entrega

- Utiliza como base el laboratorio anterior de Go to Goal.
- Completa todos los archivos solicitados.
- Realiza commits claros y ordenados.
- Verifica el funcionamiento del controlador antes del último push.
- Incluye análisis técnico y justificación de decisiones.
- Agregar los hallazgos a la entrega individual.

---
