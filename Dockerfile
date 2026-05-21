# 1. Usar una imagen ligera de Python
FROM python:3.10-slim

# 2. Configurar el directorio de trabajo dentro del contenedor
WORKDIR /app

# 3. Copiar e instalar las dependencias primero (para aprovechar la caché de Docker)
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# 4. Copiar los archivos de tu proyecto (main.py, database.py, cliente.py, adopcion.db)
COPY . .

# 5. Indicar el puerto por el que escuchará FastAPI (por defecto el 8000)
EXPOSE 8000

# 6. Comando para arrancar FastAPI usando Uvicorn
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
