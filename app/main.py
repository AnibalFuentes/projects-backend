from fastapi import FastAPI
from app.api.endpoints import router
from app.database.connection import create_tables, test_connection
import uvicorn

app = FastAPI(
    title="Creative Project Manager API",
    description="Backend para gestión de proyectos creativos con patrones de diseño",
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc"
)

@app.on_event("startup")
def on_startup():
    """Evento que se ejecuta al iniciar la aplicación"""
    # Probar conexión a la base de datos
    if test_connection():
        # Crear tablas si no existen
        create_tables()
        print("🚀 Aplicación iniciada correctamente")
    else:
        print("❌ No se pudo conectar a la base de datos")

@app.get("/")
def read_root():
    return {
        "message": "Creative Project Manager API",
        "version": "1.0.0",
        "docs": "/docs"
    }

@app.get("/health")
def health_check():
    """Endpoint para verificar el estado de la aplicación"""
    return {
        "status": "healthy",
        "database": "connected" if test_connection() else "disconnected"
    }

# Incluir routers
app.include_router(router, prefix="/api/v1")

if __name__ == "__main__":
    uvicorn.run(
        "app.main:app", 
        host="0.0.0.0", 
        port=8000, 
        reload=True,
        log_level="info"
    )