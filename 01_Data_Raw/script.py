import csv
import random
import math
from datetime import datetime, timedelta
from collections import defaultdict
import pandas as pd

# ==============================================
# RUTAS DE LOS ARCHIVOS (ajusta si es necesario)
# ==============================================
import os

# Copia y pega la ruta completa que ves en tu explorador de archivos
BASE_PATH = r"C:\Users\LUIS\Documents\CV\PRACTICANTE DATA\PROYECTOS\proyecto-auditoria\01_Data_Raw"

PATH_NOMINA  = os.path.join(BASE_PATH, "Master_HR_Staff_2026.csv")
PATH_CRM     = os.path.join(BASE_PATH, "CRM_Cust_Base.csv")
PATH_VENTAS  = os.path.join(BASE_PATH, "Daily_Sales_Report.csv")

# ==============================================
# CONFIGURACIÓN
# ==============================================

NUM_TICKETS = 12000
START_DATE = datetime(2026, 1, 1)
END_DATE = datetime(2026, 3, 31)

# ==============================================
# LECTURA DE DATOS REALES
# ==============================================

# 1. Nómina - empleados (Agent_ID)
df_nomina = pd.read_csv(PATH_NOMINA)
df_nomina['Fecha_Ingreso'] = pd.to_datetime(df_nomina['Fecha_Ingreso'])

# Todos los agentes válidos
agentes = df_nomina['Cod_Emp'].tolist()

# 5 agentes más nuevos (por Fecha_Ingreso)
agentes_nuevos = df_nomina.sort_values('Fecha_Ingreso', ascending=False).head(5)['Cod_Emp'].tolist()

# 2 agentes "expertos" (más antiguos o criterio que prefieras - aquí los más antiguos)
agentes_expertos = df_nomina.sort_values('Fecha_Ingreso').head(2)['Cod_Emp'].tolist()

print("Agentes nuevos detectados:", agentes_nuevos)
print("Agentes expertos detectados:", agentes_expertos)

# 2. CRM - clientes y regiones
df_crm = pd.read_csv(PATH_CRM)
clientes = df_crm['Customer_ID'].tolist()

# Diccionario Customer_ID → Región
cliente_region = dict(zip(df_crm['Customer_ID'], df_crm['Region']))

# Clientes de Arequipa
clientes_arequipa = df_crm[df_crm['Region'] == 'Arequipa']['Customer_ID'].tolist()

# 3. Ventas - pagos Pending por cliente
df_ventas = pd.read_csv(PATH_VENTAS)
pending_por_cliente = df_ventas[df_ventas['Payment_Status'] == 'Pending']['Customer_ID'].value_counts().to_dict()

# ==============================================
# CATEGORÍAS Y PESOS BASE
# ==============================================

CATEGORIAS = ['Averia Tecnica', 'Facturacion', 'Configuracion', 'Reclamo Comercial']
CATEGORIA_BASE_WEIGHTS = [0.45, 0.25, 0.18, 0.12]

# ==============================================
# FUNCIONES AUXILIARES
# ==============================================

def random_ticket_date():
    """Mayor volumen en marzo (tendencia creciente)"""
    days_total = (END_DATE - START_DATE).days
    day = int(random.triangular(0, days_total, days_total * 0.75))
    base_date = START_DATE + timedelta(days=day)
    hour = random.randint(0, 23)
    return base_date + timedelta(hours=hour)


def lognormal_resolution_time(mean_hours=12, sigma=1.2):
    """Distribución log-normal: mayoría rápida, cola larga"""
    mu = math.log(mean_hours) - (sigma**2)/2
    return round(math.exp(random.gauss(mu, sigma)), 1)


def apply_policies(customer_id, agent_id):
    """
    Aplica reglas de negocio y retorna: categoria, tiempo_hrs, estado
    """
    categoria = random.choices(CATEGORIAS, weights=CATEGORIA_BASE_WEIGHTS, k=1)[0]
    tiempo_hrs = lognormal_resolution_time()

    # 1. Crisis Regional - Arequipa
    if customer_id in clientes_arequipa:
        if random.random() < 0.70:
            categoria = 'Averia Tecnica'
            tiempo_hrs *= 1.40  # 40% más lento

    # 2. Agentes nuevos → más lentos + más abiertos
    if agent_id in agentes_nuevos:
        tiempo_hrs *= random.uniform(1.25, 1.80)
        if random.random() < 0.15:
            return categoria, tiempo_hrs, 'Abierto'

    # Agentes expertos → más rápidos
    if agent_id in agentes_expertos:
        tiempo_hrs = max(1.0, tiempo_hrs * random.uniform(0.4, 0.7))

    # 3. Pagos Pending → alta probabilidad de Facturación
    pending_count = pending_por_cliente.get(customer_id, 0)
    if pending_count > 0 and random.random() < 0.65:
        categoria = 'Facturacion'
        tiempo_hrs *= random.uniform(1.10, 1.35)

    # Estado base
    estado = 'Abierto' if random.random() < 0.08 else 'Cerrado'

    return categoria, round(tiempo_hrs, 1), estado


# ==============================================
# GENERACIÓN DE TICKETS
# ==============================================

tickets = []

for i in range(1, NUM_TICKETS + 1):
    ticket_id = f"INC-{i+10000:05d}"  # INC-10001 ...
    customer_id = random.choice(clientes)
    agent_id = random.choice(agentes)
    
    fecha_creacion = random_ticket_date()
    
    categoria, tiempo_hrs, estado = apply_policies(customer_id, agent_id)
    
    tickets.append({
        "Ticket_ID": ticket_id,
        "Customer_ID": customer_id,
        "Agent_ID": agent_id,
        "Categoria_Reclamo": categoria,
        "Tiempo_Resolucion_Hrs": tiempo_hrs,
        "Estado_Ticket": estado,
        "Fecha_Creacion": fecha_creacion.strftime("%Y-%m-%d")
    })

# Ordenar por fecha de creación
tickets.sort(key=lambda x: x["Fecha_Creacion"])

# ==============================================
# GUARDAR CSV
# ==============================================

with open('ServiceDesk_Tickets_Dump.csv', 'w', newline='', encoding='utf-8') as f:
    fieldnames = [
        "Ticket_ID", "Customer_ID", "Agent_ID",
        "Categoria_Reclamo", "Tiempo_Resolucion_Hrs",
        "Estado_Ticket", "Fecha_Creacion"
    ]
    writer = csv.DictWriter(f, fieldnames=fieldnames)
    writer.writeheader()
    writer.writerows(tickets)

print(f"Generado ServiceDesk_Tickets_Dump.csv con {len(tickets)} tickets.")
print(f"Agentes nuevos usados: {len(agentes_nuevos)}")
print(f"Agentes expertos usados: {len(agentes_expertos)}")
print(f"Clientes de Arequipa detectados: {len(clientes_arequipa)}")
print("Políticas aplicadas con datos reales de nómina, CRM y ventas.")