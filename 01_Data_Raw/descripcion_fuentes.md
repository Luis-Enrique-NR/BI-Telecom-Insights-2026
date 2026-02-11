## Descripción de las fuentes de datos

### 1. CSV: Master_HR_Staff_2026.csv
Sistema de Nómina
- Cod_Emp: (EMP-001, EMP-002)
- Nombre_Apellidos: (Juan Perez, Maria Garcia)
- Email_Corporativo: (jperez@empresa.com)
- Fecha_Ingreso: (2023-01-15)
- Fecha_Baja: (2026-02-01, NULL)
- Departamento_Sede: (Ventas-Lima_Norte, TI-Trujillo)
- Sueldo_Base: (3500, 5000)
- Estado_Contrato: (Activo, Cesado)

### 2. CSV: CRM_Cust_Base.csv
CRM de Clientes
- Customer_ID: (CUST-9901)
- Cliente_Nombre: (Carlos Ruiz)
- DNI_Cliente: (45882233)
- Tipo_Plan: (Postpago, Prepago)
- Segmento: (B2C, B2B)
- Region: (Lima, Arequipa)

### 3. Excel: SKU_Portfolio_Prices.xlsx
Catálogo de Marketing
- Product_SKU: (SKU-102, SKU-505)
- Nombre_Servicio: (Internet Fibra 200MB, Plan Max Ilimitado)
- Categoria: (Hogar, Movil)
- Base_Price: (89.90, 55.00)
- Commission_Rate: (0.05, 0.10)

### 4. Archivo plano: SYS_LOG_AUDIT.txt
Logs del Directorio Activo
- Timestamp: (2026-01-20 14:30:05)
- User_Code: (EMP-001)
- App_Access: (SAP_Finanzas, CRM_Ventas)
- IP_Address: (192.168.1.55)
- Action_Type: (Login, Export_Data, Delete_Record)
- Result_ID: (200, 403)

### 5. CSV: Daily_Sales_Report.csv
Sistema de Transacciones
- Transaction_ID: (TKT-9921)
- Date_Ref: (2026-01-10)
- Seller_ID: (EMP-442)
- Customer_ID: (CUST-9901)
- Product_SKU: (SKU-102)
- Total_Price: (89.90)
- Payment_Status: (Paid, Pending)

### 6. CSV: NPS_Survey_Feedback.csv
Herramienta de Encuestas
- Survey_Date: (2026-01-15)
- Customer_ID: (CUST-9901)
- Puntuacion: (9, 3)
- Comentario_Abierto: ("Excelente atencion", "Muy lento el internet")
- Canal_Encuesta: (SMS, Email, Llamada, App)
- Motivo: (Precio, Calidad de Señal, Atención al Cliente, Tiempo de Espera)
- Transaction_ID (Opcional pero potente para vincular la encuesta con una venta específica y saber si el cliente está feliz con lo que acaba de comprar)

### 7. CSV: ServiceDesk_Tickets_Dump.csv
Sistema de Soporte
- Ticket_ID: (INC-5582)
- Customer_ID: (CUST-9901)
- Agent_ID: (EMP-110)
- Categoria_Reclamo: (Averia Tecnica, Facturacion)
- Tiempo_Resolucion_Hrs: (24, 48)
- Estado_Ticket: (Cerrado, Abierto)

### 8. Excel: Budget_Sales_FY26.xlsx
Archivo de Planeamiento Finanzas
- Mes: (Enero, Febrero)
- Sede: (Lima_Norte, Trujillo)
- Target_Revenue: (150000)
- Target_Sales_Qty: (500)


---

## Objetivos de Negocio y Hallazgos Críticos

### 1. Auditoría y Control de Riesgos (Seguridad Forense)
El objetivo es detectar brechas de seguridad y cumplimiento mediante el cruce de RRHH con Logs.

- Detección de "Usuarios Fantasma": Identificar accesos realizados por empleados cuya Fecha_Baja ya pasó o tienen Estado_Contrato = "Cesado".
- Análisis de Acciones Críticas: Monitorear el Action_Type de tipo "Delete_Record" o "Export_Data" realizado fuera de horarios de oficina o desde IPs inusuales.
- Tasa de Intrusión (Fuerza Bruta): Calcular el ratio de Result_ID = 403 (Fallo) por usuario para identificar bloqueos de cuenta o intentos de acceso no autorizados a App_Access sensibles como "SAP_Finanzas".

### 2. Ventas y Productividad (Efectividad Comercial)
El objetivo es medir el rendimiento real comparándolo con el presupuesto y la integridad del proceso.

- Cumplimiento de Cuota (Real vs. Budget): Comparar el Total_Price de las ventas contra el Target_Revenue del archivo de Finanzas, segmentado por Sede.
- Integridad de la Venta: Validar que cada Seller_ID en el reporte de ventas exista y esté "Activo" en la nómina. (Detectar ventas asignadas a códigos inexistentes).
- Mix de Producto y Comisiones: Identificar qué Categoria (Hogar o Móvil) genera más ingresos y calcular la comisión proyectada para el equipo comercial basada en el Commission_Rate.

### 3. Experiencia del Cliente (CX) y Retención
El objetivo es entender la salud de la cartera y prevenir la fuga de clientes.

- Correlación NPS vs. Soporte: Analizar si los clientes con Puntuacion baja (Detractores) coinciden con aquellos que tienen Tiempo_Resolucion_Hrs altos en sus tickets de soporte.
- Identificación de "Puntos de Dolor": Categorizar los reclamos (Categoria_Reclamo) que generan los NPS más bajos para priorizar mejoras operativas.
- Impacto de la Atención en el Ingreso: Cruzar los tickets abiertos con el Total_Price del cliente para identificar el "Monto en Riesgo" (clientes valiosos que están teniendo una mala experiencia).
