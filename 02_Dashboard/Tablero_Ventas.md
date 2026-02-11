# Documentación Técnica: Tablero de Control de Ventas FY26

## 1. Objetivo del Reporte
Monitorear el desempeño comercial de la organización comparando las ventas reales contra los objetivos establecidos (**Targets**) en el presupuesto anual 2026. El tablero permite identificar brechas de ingresos por sede, vendedor y tipo de servicio.

---

### Vista Previa
![Dashboard Ventas](Dashboard_Ventas.png)

---

## 2. Estructura de Datos (Modelo)
El reporte se basa en un esquema en estrella que integra ventas, recursos humanos y planificación financiera:

* **Tablas de Hechos (Fact Tables):**
    * `Daily_Sales_Report`: Detalle transaccional de ventas diarias.
    * `Budget_Sales_FY26`: Contiene el **Presupuesto de Ventas** (Metas mensuales de ingresos y cantidad por sede).
* **Tablas de Dimensiones (Dim Tables):**
    * **Calendario**: Dimensión maestra de tiempo vinculada por fecha.
    * **Master_HR_Staff_2026**: Relaciona a los vendedores con sus respectivas sedes de operación.
    * **SKU_Portfolio_Prices**: Catálogo de servicios, precios base y comisiones.
    * **Sedes (Dim_Sede)**: Tabla maestra creada para normalizar el filtrado entre RRHH y Presupuesto.

---

## 3. Definición de KPIs Principales
| KPI | Fórmula / Lógica | Descripción |
| :--- | :--- | :--- |
| **Ventas Totales** | `SUM(Total_Price)` | Ingreso total bruto recaudado en el periodo. |
| **% de Cumplimiento** | `Ventas Totales / Target_Revenue` | Nivel de logro respecto al presupuesto de ingresos (82.12% actual). |
| **Gap de Ingresos** | `Target_Revenue - Ventas Totales` | Monto pendiente por recaudar para alcanzar el presupuesto (S/ 367.93 mil). |
| **Venta Media (Ticket)** | `Ventas Totales / DISTINCTCOUNT(Transaction_ID)` | Valor promedio de cada transacción realizada (S/ 122.02). |

---

## 4. Visualizaciones y Análisis
* **Análisis de Tendencia Temporal**: Gráfico de columnas y líneas que compara la venta mensual contra la curva del presupuesto. Permite visualizar la estacionalidad y el incremento de metas hacia marzo.
* **Cumplimiento por Sede**: Gráfico de barras agrupadas que desglosa el performance por ciudad. Permite identificar que **Lima Norte** presenta un mejor ratio de cumplimiento frente a **Arequipa**.
* **Top 10 Vendedores**: Ranking de participación sobre la venta total. Identifica a los perfiles con mayor impacto en la recaudación.
* **Detalle por Servicio**: Matriz que muestra el rendimiento individual de cada SKU (Fibra, Planes Móviles, etc.) frente a su volumen de venta.

---

## 5. Notas sobre el Presupuesto (Budget vs Target)
Es importante notar que en este tablero, el término **Presupuesto** se refiere al **Presupuesto de Ventas** (Ingresos esperados). 
* El campo `Target_Revenue` representa la meta financiera derivada de dicho presupuesto.
* El campo `Target_Sales_Qty` representa la meta operativa en unidades.

---

## 6. Instrucciones de Uso
1. **Filtros**: Utilice el segmentador de **Servicio** para analizar líneas de negocio específicas.
2. **Interactividad**: Al seleccionar una sede en los gráficos, todo el reporte se filtrará automáticamente para mostrar la realidad de esa zona geográfica.
3. **Actualización**: El reporte consume datos de las tablas transaccionales y de planificación fiscal 2026.