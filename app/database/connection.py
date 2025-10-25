from sqlalchemy import create_engine, text
from sqlalchemy.orm import sessionmaker
from sqlalchemy.ext.declarative import declarative_base
import os
from dotenv import load_dotenv

# Cargar variables de entorno
load_dotenv()

# Configuración de la base de datos
DATABASE_URL = os.getenv(
    "DATABASE_URL", 
    "postgresql://postgres:password@localhost:5432/creative_projects"
)

# Crear engine de SQLAlchemy
engine = create_engine(
    DATABASE_URL,
    pool_pre_ping=True,
    pool_recycle=3600,
    echo=True  # Para debug
)

# SessionLocal para dependencias de FastAPI
SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)

# Base para modelos
Base = declarative_base()

def get_db():
    """
    Dependency para FastAPI que provee una sesión de base de datos
    """
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

def create_tables():
    """
    Crea todas las tablas en la base de datos
    """
    from app.models.database_models import Base
    try:
        Base.metadata.create_all(bind=engine)
        print("✅ Tablas creadas exitosamente")
    except Exception as e:
        print(f"❌ Error creando tablas: {e}")
        raise

def get_engine():
    """
    Retorna el engine de la base de datos para uso externo
    """
    return engine

def test_connection():
    """
    Función para probar la conexión a la base de datos
    """
    try:
        with engine.connect() as conn:
            # Usar text() para crear una expresión SQL
            result = conn.execute(text("SELECT version();"))
            version = result.fetchone()
            print(f"✅ Conexión a PostgreSQL exitosa: {version[0]}")
            return True
    except Exception as e:
        print(f"❌ Error conectando a PostgreSQL: {e}")
        return False

# Probar conexión al importar el módulo
if __name__ == "__main__":
    test_connection()