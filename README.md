# Proyecto de Inteligencia de Negocios: Auditoría, optimización de Operaciones y Experiencia del Cliente (Telecom-Retail 2026)

## 1. Introducción al Proyecto
El presente proyecto nace de la necesidad de consolidar una visión de 360 grados sobre las operaciones de una compañía de servicios. En el entorno corporativo actual, los datos suelen residir en silos (ventas, atención al cliente, recursos humanos y logs de sistemas), lo que impide identificar causas raíz de problemas complejos. 

Este repositorio simula un entorno empresarial, donde se han integrado diversas fuentes de datos para resolver una problemática común: la desconexión entre el rendimiento técnico, la lealtad del cliente y la seguridad de la información.

---

## 2. Problemática y Áreas de Impacto
El proyecto aborda tres ejes críticos que impactan directamente en la rentabilidad y sostenibilidad de la empresa:

* **Fricción Operativa y Lealtad (CX):** El reto consiste en demostrar cómo las ineficiencias en el soporte técnico afectan la percepción de marca.
* **Gestión de Riesgos y Seguridad Forense:** La simulación expone brechas de seguridad donde personal cesado mantiene accesos activos, permitiendo la detección de transacciones irregulares y riesgos de fuga de información.
* **Eficiencia Comercial por Sedes:** Se analiza la disparidad de rendimiento entre regiones, buscando identificar puntos de dolor y oportunidades de mejora.

**Áreas Relacionadas:** Experiencia del Cliente (CX), Operaciones (Service Desk), Recursos Humanos (HR), Auditoría de Sistemas y Ventas.

---

## 3. Arquitectura del Modelo de Datos
Para simular un entorno real, se diseñó un modelo de datos tipo **Copo de Nieve** que garantiza integridad y escalabilidad. La arquitectura permite la trazabilidad completa del dato: desde el empleado que realiza una venta hasta el ticket de soporte generado por ese mismo cliente meses después.

![Modelo de Datos](Modelo_Datos.png)

---

## 4. Competencias de Power BI puestas a prueba
El desarrollo de este ecosistema ha exigido la aplicación de competencias técnicas de nivel avanzado, validadas mediante la resolución de los siguientes desafíos:

* **Modelado de Datos Complejo:** Implementación de relaciones (cardinalidad), así como la gestión de tablas de hechos y dimensiones desconectadas.
* **DAX Avanzado (Contexto de Filtro):** Uso de funciones de inteligencia de tiempo, cálculos de acumulados para análisis de Pareto y, fundamentalmente, la manipulación de la dirección del filtro mediante `CROSSFILTER` para permitir el flujo de datos entre dimensiones no relacionadas directamente.
* **Visualización de Datos (UI/UX):** Diseño de interfaces orientadas a la toma de decisiones, aplicando jerarquía visual y uso de contenedores para mejorar la legibilidad gerencial.
* **Lógica de Negocio en ETL:** Transformación y limpieza de datos mediante Power Query para normalizar fechas, códigos de empleados y categorías de servicios.

---

## 5. Resumen de Dashboards Incluidos

### A. Dashboard de Experiencia del Cliente (CX)
Se enfoca en la correlación entre el NPS y los tiempos de resolución. Destaca el hallazgo de la sede **Trujillo**, donde la alta satisfacción en el trato no compensa la lentitud técnica, generando un riesgo latente de fuga de clientes.

### B. Tablero de Auditoría y Control de Riesgos
Una herramienta forense que cruza los logs de sistemas con la base de datos de RRHH para detectar accesos de "usuarios fantasma" y transacciones ejecutadas después de la fecha de cese.

### C. Análisis de Ventas y Cumplimiento de Presupuesto
Evaluación del desempeño comercial frente a las metas establecidas (`Budget`), permitiendo identificar qué servicios (especialmente los de Fibra) requieren mayor empuje publicitario o corrección operativa.

---

## 6. Conclusión Estratégica
Este proyecto demuestra que la verdadera ventaja competitiva de una organización no reside en acumular datos, sino en la capacidad de conectarlos. Tras el análisis integral de los tres frentes, se han extraído las siguientes conclusiones estratégicas:

1.  **Priorización de Infraestructura:** El análisis de motivos de insatisfacción revela que la **"Calidad de Señal"** es el detractor principal. Al cruzarlo con el análisis de ventas, se observa que los servicios de **Fibra** son los de mayor ticket pero los de mayor riesgo de fuga (*churn*). Se recomienda reasignar presupuesto de marketing hacia mantenimiento preventivo de red en zonas críticas.
2.  **Gobernanza de Accesos:** Se ha cuantificado un riesgo de auditoría de **S/ 465.50 mil** por transacciones irregulares. Es imperativo automatizar el *trigger* de baja de credenciales en IT apenas se procese el cese en Recursos Humanos para cerrar la brecha del 27.54%.
3.  **Eficiencia Operativa Regional:** Trujillo presenta un desfase crítico entre trato y resolución. Se sugiere un intercambio de mejores prácticas de soporte técnico entre las sedes de **Lima Norte (14 hrs)** y **Trujillo (17 hrs)** para estandarizar la experiencia del cliente a nivel nacional.
4.  **Enfoque Comercial:** Con un cumplimiento de meta del **82.12%**, la organización debe enfocar sus esfuerzos en cerrar el gap de ingresos de **S/ 367.93 mil**, apalancándose en los vendedores con mayor tasa de participación.