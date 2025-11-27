from pymongo import MongoClient
from datetime import datetime

# ===========================
# CONEXIÓN A MONGO
# ===========================
client = MongoClient("mongodb://localhost:27017")
db = client["parques_recreativos"]

# Limpieza para evitar duplicados al ejecutar varias veces
db.parques.drop()
db.atracciones.drop()
db.empleados.drop()
db.visitantes.drop()
db.visitas.drop()

# ===========================
# INSERTAR DATOS
# ===========================

# Parques
parque1 = db.parques.insert_one({
    "nombre": "Parque Central",
    "ubicacion": "Ciudad A",
    "area_m2": 50000,
    "horario_apertura": "08:00",
    "horario_cierre": "21:00"
}).inserted_id

parque2 = db.parques.insert_one({
    "nombre": "Parque La Esperanza",
    "ubicacion": "Ciudad B",
    "area_m2": 30000,
    "horario_apertura": "09:00",
    "horario_cierre": "20:00"
}).inserted_id

# Atracciones
db.atracciones.insert_many([
    {"id_parque": parque1, "nombre": "Rueda Gigante", "tipo": "Mecánica", "capacidad": 40, "edad_minima": 8},
    {"id_parque": parque1, "nombre": "Cancha Deportiva", "tipo": "Deportiva", "capacidad": 20, "edad_minima": 0},
    {"id_parque": parque2, "nombre": "Piscina Recreativa", "tipo": "Acuática", "capacidad": 60, "edad_minima": 5}
])

# Empleados
db.empleados.insert_many([
    {"id_parque": parque1, "nombre": "Ana Pérez", "cargo": "Guía", "turno": "Mañana"},
    {"id_parque": parque1, "nombre": "Luis Delgado", "cargo": "Operador", "turno": "Tarde"},
    {"id_parque": parque2, "nombre": "María López", "cargo": "Salvavidas", "turno": "Completo"}
])

# Visitantes
visitante1 = db.visitantes.insert_one({"nombre": "Carlos Gómez", "edad": 25, "ciudad": "Ciudad A"}).inserted_id
visitante2 = db.visitantes.insert_one({"nombre": "Lucía Torres", "edad": 12, "ciudad": "Ciudad C"}).inserted_id

# Registro de Visitas
db.visitas.insert_many([
    {"id_visitante": visitante1, "id_parque": parque1, "fecha": "2025-01-07", "entrada": "10:00", "salida": "14:00"},
    {"id_visitante": visitante2, "id_parque": parque2, "fecha": "2025-01-07", "entrada": "12:00", "salida": "15:00"}
])

# ===========================
# CONSULTAS BÁSICAS
# ===========================

print("\n--- TODOS LOS PARQUES ---")
for p in db.parques.find():
    print(p)

print("\n--- ATRACCIONES DEL PARQUE CENTRAL ---")
for a in db.atracciones.find({"id_parque": parque1}):
    print(a)

print("\n--- LISTA DE VISITANTES ---")
for v in db.visitantes.find():
    print(v)

# ===========================
# CONSULTAS INTERMEDIAS
# ===========================

print("\n--- ATRACCIONES ACUÁTICAS ---")
for atr in db.atracciones.find({"tipo": "Acuática"}):
    print(atr)

print("\n--- EMPLEADOS QUE TRABAJAN EN PARQUE CENTRAL ---")
for emp in db.empleados.find({"id_parque": parque1}):
    print(emp)

print("\n--- PARQUES QUE ABREN ANTES DE LAS 9AM ---")
for p in db.parques.find({"horario_apertura": {"$lt": "09:00"}}):
    print(p)

# ===========================
# CONSULTAS AVANZADAS
# ===========================

print("\n--- VISITAS CON JOIN (lookup) ---")
pipeline = [
    {
        "$lookup": {
            "from": "visitantes",
            "localField": "id_visitante",
            "foreignField": "_id",
            "as": "visitante"
        }
    },
    {"$unwind": "$visitante"},
    {
        "$lookup": {
            "from": "parques",
            "localField": "id_parque",
            "foreignField": "_id",
            "as": "parque"
        }
    },
    {"$unwind": "$parque"}
]
for v in db.visitas.aggregate(pipeline):
    print(v)

print("\n--- CUÁNTAS ATRACCIONES TIENE CADA PARQUE ---")
pipeline = [
    {
        "$group": {
            "_id": "$id_parque",
            "total_atracciones": {"$sum": 1}
        }
    }
]
for r in db.atracciones.aggregate(pipeline):
    print(r)

print("\n--- PROMEDIO DE CAPACIDAD POR TIPO DE ATRACCIÓN ---")
pipeline = [
    {
        "$group": {
            "_id": "$tipo",
            "capacidad_promedio": {"$avg": "$capacidad"}
        }
    }
]
for r in db.atracciones.aggregate(pipeline):
    print(r)

print("\n--- VISITANTES MENORES DE EDAD ---")
for v in db.visitantes.find({"edad": {"$lt": 18}}):
    print(v)

print("\n--- ATRACCIONES APTAS PARA NIÑOS (edad_minima <= 5) ---")
for a in db.atracciones.find({"edad_minima": {"$lte": 5}}):
    print(a)

print("\n--- EMPLEADOS AGRUPADOS POR CARGO ---")
pipeline = [
    {"$group": {"_id": "$cargo", "cantidad": {"$sum": 1}}}
]
for c in db.empleados.aggregate(pipeline):
    print(c)
