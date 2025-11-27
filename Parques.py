import sqlite3

# ============================
# CONEXIÓN A LA BASE DE DATOS
# ============================
conn = sqlite3.connect("parques.db")
cursor = conn.cursor()

# ============================
# CREACIÓN DE TABLAS
# ============================
cursor.execute("""
CREATE TABLE IF NOT EXISTS Parque (
    id_parque INTEGER PRIMARY KEY AUTOINCREMENT,
    nombre TEXT NOT NULL,
    ubicacion TEXT NOT NULL,
    area_m2 INTEGER,
    horario_apertura TEXT,
    horario_cierre TEXT
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS Atraccion (
    id_atraccion INTEGER PRIMARY KEY AUTOINCREMENT,
    id_parque INTEGER,
    nombre TEXT,
    tipo TEXT,
    capacidad INTEGER,
    edad_minima INTEGER,
    FOREIGN KEY(id_parque) REFERENCES Parque(id_parque)
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS Empleado (
    id_empleado INTEGER PRIMARY KEY AUTOINCREMENT,
    id_parque INTEGER,
    nombre TEXT,
    cargo TEXT,
    turno TEXT,
    FOREIGN KEY(id_parque) REFERENCES Parque(id_parque)
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS Visitante (
    id_visitante INTEGER PRIMARY KEY AUTOINCREMENT,
    nombre TEXT,
    edad INTEGER,
    ciudad TEXT
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS RegistroVisita (
    id_visita INTEGER PRIMARY KEY AUTOINCREMENT,
    id_visitante INTEGER,
    id_parque INTEGER,
    fecha TEXT,
    hora_entrada TEXT,
    hora_salida TEXT,
    FOREIGN KEY(id_visitante) REFERENCES Visitante(id_visitante),
    FOREIGN KEY(id_parque) REFERENCES Parque(id_parque)
)
""")

conn.commit()

# ============================
# INSERCIÓN DE DATOS
# ============================
cursor.execute("""
INSERT INTO Parque (nombre, ubicacion, area_m2, horario_apertura, horario_cierre)
VALUES
('Parque Central', 'Ciudad A', 50000, '08:00', '21:00'),
('Parque La Esperanza', 'Ciudad B', 30000, '09:00', '20:00')
""")

cursor.execute("""
INSERT INTO Atraccion (id_parque, nombre, tipo, capacidad, edad_minima)
VALUES
(1, 'Rueda Gigante', 'Juegos Mecánicos', 40, 8),
(1, 'Cancha Deportiva', 'Deportes', 20, 0),
(2, 'Piscina Recreativa', 'Acuática', 60, 5)
""")

cursor.execute("""
INSERT INTO Empleado (id_parque, nombre, cargo, turno)
VALUES
(1, 'Ana Pérez', 'Guía', 'Mañana'),
(1, 'Luis Delgado', 'Operador', 'Tarde'),
(2, 'María López', 'Salvavidas', 'Completo')
""")

cursor.execute("""
INSERT INTO Visitante (nombre, edad, ciudad)
VALUES
('Carlos Gómez', 25, 'Ciudad A'),
('Lucía Torres', 12, 'Ciudad C')
""")

cursor.execute("""
INSERT INTO RegistroVisita (id_visitante, id_parque, fecha, hora_entrada, hora_salida)
VALUES
(1, 1, '2025-01-07', '10:00', '14:00'),
(2, 2, '2025-01-07', '12:00', '15:00')
""")

conn.commit()

# ============================
# CONSULTAS SQL DE EJEMPLO
# ============================

print("\nLISTA DE PARQUES:")
for row in cursor.execute("SELECT * FROM Parque"):
    print(row)

print("\nATRACCIONES DEL PARQUE CENTRAL:")
for row in cursor.execute("""
SELECT Atraccion.nombre, Atraccion.tipo, Atraccion.capacidad
FROM Atraccion
JOIN Parque ON Parque.id_parque = Atraccion.id_parque
WHERE Parque.nombre = 'Parque Central';
"""):
    print(row)

print("\nVISITAS REGISTRADAS:")
for row in cursor.execute("""
SELECT Visitante.nombre, Parque.nombre, fecha, hora_entrada, hora_salida
FROM RegistroVisita
JOIN Visitante ON Visitante.id_visitante = RegistroVisita.id_visitante
JOIN Parque ON Parque.id_parque = RegistroVisita.id_parque;
"""):
    print(row)

# Cerrar conexión
conn.close()
