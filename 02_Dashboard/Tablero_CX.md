# Documentación Técnica: Tablero de Experiencia del Cliente (CX) y Eficiencia Operativa

## 1. Visión General
Este dashboard tiene como objetivo principal evaluar la **Relación con el Cliente** mediante la correlación de la percepción subjetiva (NPS) y el rendimiento operativo (Tickets de Soporte). 

La narrativa del tablero se centra en identificar el **"Impacto de la Fricción Operativa en la Lealtad"**, exponiendo cómo los tiempos de resolución prolongados y las fallas técnicas específicas (Calidad de Señal) degradan el valor de la marca y ponen en riesgo la facturación de servicios críticos.

---

### Vista Previa
![Dashboard CX](Dashboard_CX.png)

---

## 2. Arquitectura de Datos y Modelo
El tablero utiliza un modelo de datos extendido para permitir el filtrado cruzado entre departamentos que usualmente no se comunican:
- **Relación de Percepción:** `NPS_Survey_Feedback` conectado a `CRM_Cust_Base` mediante `Customer_ID`.
- **Relación de Operaciones:** `ServiceDesk_Tickets_Dump` conectado a `CRM_Cust_Base` mediante `Customer_ID`.
- **Puente de Filtrado:** Uso de **Relaciones Bidireccionales** y la función DAX `CROSSFILTER()` para permitir que los filtros de `Sedes` y `Ventas` afecten los resultados de satisfacción, superando la limitación de la cardinalidad unidireccional.

---

## 3. Indicadores Clave de Desempeño (KPIs)

| KPI | Descripción | Lógica DAX / Cálculo |
| :--- | :--- | :--- |
| **NPS General** | Índice de lealtad neta. Mide la probabilidad de recomendación. | `VAR %Prom = DIVIDE([Cant_Prom], [Total_Surveys]) VAR %Detr = DIVIDE([Cant_Detr], [Total_Surveys]) RETURN (%Prom - %Detr) * 100` |
| **Puntuación Promedio** | Calificación media del cliente en una escala del 1 al 10. | `AVERAGE(NPS_Survey_Feedback[Puntuacion])` |
| **% de Resolución de Tickets** | Eficiencia operativa en el cumplimiento de cierres de casos. | `DIVIDE(CALCULATE(COUNT(Tickets[ID]), Tickets[Estado]="Cerrado"), COUNT(Tickets[ID]))` |
| **TMR (Tiempo Medio de Res.)** | Velocidad promedio de respuesta técnica ante una incidencia. | `AVERAGE(ServiceDesk_Tickets_Dump[Tiempo_Resolucion_Hrs])` |

---

## 4. Visualizaciones y Análisis de Hallazgos

### A. Ranking de Desempeño por Sede
- **Propósito:** Contrastar la satisfacción percibida contra la eficiencia técnica por ubicación geográfica.
- **Métricas:** NPS, Ventas Totales, Tiempo de Resolución y Conteo de Encuestas.
- **Insight Crítico:** Trujillo es la sede con una puntuación de trato aceptable (5.63) pero con el peor rendimiento técnico del país (17 hrs de resolución) y el NPS más volátil.

### B. Relación: Volumen de Quejas vs. Impacto en Ventas (Pareto)
- **Propósito:** Priorizar la atención en los servicios que generan más fricción y representan mayor riesgo financiero.
- **Configuración:** Barras (Conteo de Tickets por SKU) vs. Línea (% Acumulado de Ventas).
- **Análisis:** Permite detectar "Servicios Tóxicos" (pocos ingresos, muchas quejas) y proteger los "Servicios Core" (Alta facturación, alta criticidad de soporte).

### C. Principales Causas de Insatisfacción (Voz del Cliente)
- **Propósito:** Categorizar los motivos de detracción para dirigir las inversiones de infraestructura.
- **Hallazgo:** La **"Calidad de Señal"** es el detractor dominante (1,812 menciones), seguida por el **"Precio"**, lo que sugiere que la insatisfacción no es por el costo, sino por la relación costo-beneficio del servicio técnico.

### D. Composición de la Lealtad (Anillo de Segmentación)
- **Propósito:** Visualizar la distribución de Promotores, Pasivos y Detractores.
- **Insight:** El volumen de **Pasivos** representa una oportunidad de retención inmediata; una mejora en el Tiempo Promedio de Resolución (TPR) podría convertirlos en Promotores antes de que migren a la competencia.

---

## 5. Conclusiones y Recomendaciones de Negocio
1. **Prioridad Técnica:** Ejecutar un plan de mantenimiento preventivo en la infraestructura de red de la zona **Trujillo** para reducir el TPR de 17 a 14 horas.
2. **Estrategia de Producto:** Revisar el SLA de los servicios de **Fibra**, ya que son los que presentan mayor recurrencia de quejas en el Pareto de ventas.
3. **Gestión de CX:** Implementar un protocolo para contactar a los detractores que marcaron "Calidad de Señal" en las últimas 48 horas, mitigando el riesgo de fuga.