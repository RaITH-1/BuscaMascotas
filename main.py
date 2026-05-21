from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List, Optional
from fastapi.middleware.cors import CORSMiddleware

from database import conn

app = FastAPI(
    title="API de Adopción y Mascotas Perdidas",
    description="API CRUD para gestionar mascotas en adopción y mascotas perdidas con SQLite.",
    version="1.0"
)

# 2. Configura los permisos de CORS (Copia y pega esto)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Permite que cualquier origen (como tu puerto 5500) consulte la API
    allow_credentials=True,
    allow_methods=["*"],  # Permite GET, POST, PUT, DELETE, etc.
    allow_headers=["*"],  # Permite cualquier cabecera
)

# Modelos Pydantic
class MascotaAdopcion(BaseModel):
    id: Optional[int] = None
    nombre: str
    especie: str
    raza: str
    edad: int
    ubicacion: str
    estado_adopcion: str

class MascotaPerdida(BaseModel):
    id: Optional[int] = None
    nombre: str
    especie: str
    raza: str
    descripcion: str
    fecha_extravio: str
    ubicacion_extravio: str
    contacto_dueno: str
    estado_busqueda: str

# ==================== ENDPOINTS ADOPCIÓN ====================

@app.get("/adopcion", response_model=List[MascotaAdopcion])
def obtener_mascotas_adopcion():
    cursor = conn.cursor()
    cursor.execute(
        "SELECT id, nombre, especie, raza, edad, ubicacion, estado_adopcion FROM mascotas_adopcion"
    )
    filas = cursor.fetchall()
    return [dict(fila) for fila in filas]

@app.get("/adopcion/{id}", response_model=MascotaAdopcion)
def obtener_mascota_adopcion(id: int):
    cursor = conn.cursor()
    cursor.execute(
        "SELECT id, nombre, especie, raza, edad, ubicacion, estado_adopcion FROM mascotas_adopcion WHERE id = ?",
        (id,)
    )
    fila = cursor.fetchone()
    if fila is None:
        raise HTTPException(status_code=404, detail="Mascota en adopción no encontrada")
    return dict(fila)

@app.post("/adopcion", response_model=MascotaAdopcion, status_code=201)
def crear_mascota_adopcion(mascota: MascotaAdopcion):
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO mascotas_adopcion (nombre, especie, raza, edad, ubicacion, estado_adopcion) VALUES (?, ?, ?, ?, ?, ?)",
        (mascota.nombre, mascota.especie, mascota.raza, mascota.edad, mascota.ubicacion, mascota.estado_adopcion)
    )
    conn.commit()
    mascota_id = cursor.lastrowid
    cursor.execute(
        "SELECT id, nombre, especie, raza, edad, ubicacion, estado_adopcion FROM mascotas_adopcion WHERE id = ?",
        (mascota_id,)
    )
    return dict(cursor.fetchone())

@app.put("/adopcion/{id}", response_model=MascotaAdopcion)
def actualizar_mascota_adopcion(id: int, mascota: MascotaAdopcion):
    cursor = conn.cursor()
    cursor.execute("SELECT id FROM mascotas_adopcion WHERE id = ?", (id,))
    if cursor.fetchone() is None:
        raise HTTPException(status_code=404, detail="Mascota en adopción no encontrada")

    cursor.execute(
        "UPDATE mascotas_adopcion SET nombre = ?, especie = ?, raza = ?, edad = ?, ubicacion = ?, estado_adopcion = ? WHERE id = ?",
        (mascota.nombre, mascota.especie, mascota.raza, mascota.edad, mascota.ubicacion, mascota.estado_adopcion, id)
    )
    conn.commit()
    cursor.execute(
        "SELECT id, nombre, especie, raza, edad, ubicacion, estado_adopcion FROM mascotas_adopcion WHERE id = ?",
        (id,)
    )
    return dict(cursor.fetchone())

@app.delete("/adopcion/{id}")
def eliminar_mascota_adopcion(id: int):
    cursor = conn.cursor()
    cursor.execute("SELECT id FROM mascotas_adopcion WHERE id = ?", (id,))
    if cursor.fetchone() is None:
        raise HTTPException(status_code=404, detail="Mascota en adopción no encontrada")

    cursor.execute("DELETE FROM mascotas_adopcion WHERE id = ?", (id,))
    conn.commit()
    return {"mensaje": "Mascota en adopción eliminada correctamente"}

# ==================== ENDPOINTS MASCOTAS PERDIDAS ====================

@app.get("/perdidas", response_model=List[MascotaPerdida])
def obtener_mascotas_perdidas():
    cursor = conn.cursor()
    cursor.execute(
        "SELECT id, nombre, especie, raza, descripcion, fecha_extravio, ubicacion_extravio, contacto_dueno, estado_busqueda FROM mascotas_perdidas"
    )
    filas = cursor.fetchall()
    return [dict(fila) for fila in filas]

@app.get("/perdidas/{id}", response_model=MascotaPerdida)
def obtener_mascota_perdida(id: int):
    cursor = conn.cursor()
    cursor.execute(
        "SELECT id, nombre, especie, raza, descripcion, fecha_extravio, ubicacion_extravio, contacto_dueno, estado_busqueda FROM mascotas_perdidas WHERE id = ?",
        (id,)
    )
    fila = cursor.fetchone()
    if fila is None:
        raise HTTPException(status_code=404, detail="Mascota perdida no encontrada")
    return dict(fila)

@app.post("/perdidas", response_model=MascotaPerdida, status_code=201)
def crear_mascota_perdida(mascota: MascotaPerdida):
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO mascotas_perdidas (nombre, especie, raza, descripcion, fecha_extravio, ubicacion_extravio, contacto_dueno, estado_busqueda) VALUES (?, ?, ?, ?, ?, ?, ?, ?)",
        (mascota.nombre, mascota.especie, mascota.raza, mascota.descripcion, mascota.fecha_extravio, mascota.ubicacion_extravio, mascota.contacto_dueno, mascota.estado_busqueda)
    )
    conn.commit()
    mascota_id = cursor.lastrowid
    cursor.execute(
        "SELECT id, nombre, especie, raza, descripcion, fecha_extravio, ubicacion_extravio, contacto_dueno, estado_busqueda FROM mascotas_perdidas WHERE id = ?",
        (mascota_id,)
    )
    return dict(cursor.fetchone())

@app.put("/perdidas/{id}", response_model=MascotaPerdida)
def actualizar_mascota_perdida(id: int, mascota: MascotaPerdida):
    cursor = conn.cursor()
    cursor.execute("SELECT id FROM mascotas_perdidas WHERE id = ?", (id,))
    if cursor.fetchone() is None:
        raise HTTPException(status_code=404, detail="Mascota perdida no encontrada")

    cursor.execute(
        "UPDATE mascotas_perdidas SET nombre = ?, especie = ?, raza = ?, descripcion = ?, fecha_extravio = ?, ubicacion_extravio = ?, contacto_dueno = ?, estado_busqueda = ? WHERE id = ?",
        (mascota.nombre, mascota.especie, mascota.raza, mascota.descripcion, mascota.fecha_extravio, mascota.ubicacion_extravio, mascota.contacto_dueno, mascota.estado_busqueda, id)
    )
    conn.commit()
    cursor.execute(
        "SELECT id, nombre, especie, raza, descripcion, fecha_extravio, ubicacion_extravio, contacto_dueno, estado_busqueda FROM mascotas_perdidas WHERE id = ?",
        (id,)
    )
    return dict(cursor.fetchone())

@app.delete("/perdidas/{id}")
def eliminar_mascota_perdida(id: int):
    cursor = conn.cursor()
    cursor.execute("SELECT id FROM mascotas_perdidas WHERE id = ?", (id,))
    if cursor.fetchone() is None:
        raise HTTPException(status_code=404, detail="Mascota perdida no encontrada")

    cursor.execute("DELETE FROM mascotas_perdidas WHERE id = ?", (id,))
    conn.commit()
    return {"mensaje": "Mascota perdida eliminada correctamente"}
