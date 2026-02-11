# Documentación Técnica: Tablero de Auditoría y Control de Riesgos (Seguridad Forense)

## 1. Visión General
Este dashboard tiene como objetivo principal la detección de brechas de seguridad y fallos de cumplimiento normativo mediante el cruce de datos de **Recursos Humanos (RRHH)**, **Logs de Auditoría de Sistemas** y **Reportes de Ventas Diarias**.

La narrativa del tablero se centra en la **"Brecha de Desincronización RRHH-TI"**, exponiendo cómo la falta de baja oportuna de accesos permite operaciones comerciales y técnicas por parte de personal cesado.

---

### Vista Previa
![Dashboard Auditoria](Dashboard_Auditoria.png)

---

## 2. Arquitectura de Datos y Modelo
El tablero se sustenta en un modelo de datos híbrido (Estrella/Copo de Nieve) con las siguientes características clave:
- **Relación Principal:** `Master_HR_Staff_2026` conectada a `Daily_Sales_Report` mediante `Cod_Emp` / `Seller_ID`.
- **Relación de Auditoría:** `SYS_LOG_AUDIT` conectada a `Master_HR_Staff_2026` mediante `User_Code` / `Cod_Emp`.
- **Lógica Forense:** Uso de la función `RELATED()` para contrastar la `Fecha_Baja` del empleado contra la `Fecha_Venta` y la `Fecha_Log`.

---

## 3. Indicadores Clave de Desempeño (KPIs)

| KPI | Descripción | Lógica DAX / Cálculo |
| :--- | :--- | :--- |
| **Transacciones de Ex-empleados** | Cantidad total de ventas realizadas por personal con estado "Cesado". | `VAR VentasAudit = FILTER(        'Daily_Sales_Report', 'Daily_Sales_Report'[Date_Ref] > RELATED('Master_HR_Staff_2026'[Fecha_Baja]) && NOT(ISBLANK(RELATED('Master_HR_Staff_2026'[Fecha_Baja]))) ) RETURN COUNTROWS(VentasAudit)` |
| **Brecha de Desincronización** | Porcentaje de ventas irregulares sobre el total de la operación. | `DIVIDE([Cant_Ventas_Post_Baja], COUNTROWS 'Daily_Sales_Report'), 0)` |
| **Monto Riesgo de Auditoría** | Valor monetario total de las transacciones ejecutadas por cuentas "fantasma". | `SUMX(FILTER('Daily_Sales_Report','Daily_Sales_Report'[Date_Ref] > RELATED('Master_HR_Staff_2026'[Fecha_Baja]) && NOT(ISBLANK(RELATED('Master_HR_Staff_2026'[Fecha_Baja])))),Daily_Sales_Report[Precio_Calculado])` |
| **Alertas de Acceso Denegado** | Intentos de acceso fallidos detectados en los logs de sistema (Código 403). | `CALCULATE(COUNT(SYS_LOG_AUDIT[Result_ID]), SYS_LOG_AUDIT[Result_ID] = "403")` |

---

## 4. Visualizaciones y Análisis de Hallazgos

### A. Reporte de Actividad de Ex-empleados (Tabla Forense)
- **Propósito:** Identificar con nombre y apellido a los sujetos de mayor riesgo.
- **Configuración:** Agrupado por `Nombre_Apellidos`.
- **Métricas Críticas:** 
    - `Máx. de Días de Exposición`: Tiempo transcurrido entre la baja oficial y la última actividad detectada.
    - `Cant. Ventas Post Cese`: Volumen de facturación irregular.
- **Insight:** Permite priorizar la investigación en usuarios quienes presentan desfases superiores a los 60 días.

### B. Recuento de Actividad por Hora y Tipo (Anomalías Horarias)
- **Propósito:** Detectar filtración de datos, manipulaciones no autorizadas o accesos fuera del horario laboral estándar que sugieran un compromiso de seguridad.
- **Configuración de Detección:** - Se ha aplicado un filtro de **Recuento de Actividad menor a 100** para limpiar el ruido estadístico de los procesos automáticos y operativos masivos de la jornada diurna.
- **Hallazgo Crítico:** Identificación de picos de acciones tipo `Export_Data` y `View_Record` durante la madrugada, , lo que constituye un indicador directo de comportamiento malicioso o extracción de activos de información por parte de usuarios fantasma.

### C. Recuento de Actividad por Dirección IP (Treemap)
- **Propósito:** Identificar el origen de ataques de fuerza bruta o accesos no autorizados.
- **Uso:** El tamaño del cuadro indica la recurrencia de la IP. Las IPs con mayor volumen y resultados "403" son marcadas para bloqueo inmediato en el Firewall.

### D. Actividad por Aplicación y Sede (Barras Horizontales)
- **Propósito:** Identificar qué sistemas son los más vulnerables.
- **Insight:** El **SGA** y el **Portal de Empleados** concentran el mayor ruido, pero el filtrado permite observar intentos de acceso en aplicaciones críticas como **SAP Finanzas**.

---

## 5. Conclusiones y Recomendaciones de Negocio
1. **Acción Inmediata:** Revocación de credenciales para los 11 usuarios detectados en el reporte de "Días de Exposición" > 30.
2. **Mejora de Proceso:** Implementar un *trigger* automatizado entre el sistema de Nómina y el Active Directory para que la baja en RRHH deshabilite el acceso a TI en tiempo real.
3. **Investigación:** Realizar una auditoría de las IP detectadas con actividad de `Export_Data` en horas de madrugada para descartar fuga de base de datos de clientes.
