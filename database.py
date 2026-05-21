import sqlite3

conn = sqlite3.connect("adopcion.db", check_same_thread=False)
conn.row_factory = sqlite3.Row

cursor = conn.cursor()

# Tabla para mascotas en adopción
cursor.execute(
    """
    CREATE TABLE IF NOT EXISTS mascotas_adopcion (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        nombre TEXT,
        especie TEXT,
        raza TEXT,
        edad INTEGER,
        ubicacion TEXT,
        estado_adopcion TEXT
    )
    """
)

# Tabla para mascotas perdidas
cursor.execute(
    """
    CREATE TABLE IF NOT EXISTS mascotas_perdidas (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        nombre TEXT,
        especie TEXT,
        raza TEXT,
        descripcion TEXT,
        fecha_extravio TEXT,
        ubicacion_extravio TEXT,
        contacto_dueno TEXT,
        estado_busqueda TEXT
    )
    """
)

conn.commit()
