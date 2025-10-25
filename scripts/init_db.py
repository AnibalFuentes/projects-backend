#!/usr/bin/env python3
"""
Script para inicializar la base de datos
"""
import sys
import os

# Agregar el directorio app al path
sys.path.append(os.path.join(os.path.dirname(__file__), '..'))

from app.database.connection import create_tables, test_connection

def init_database():
    """Inicializa la base de datos creando todas las tablas"""
    print("🔄 Inicializando base de datos...")
    
    if test_connection():
        create_tables()
        print("✅ Base de datos inicializada correctamente")
    else:
        print("❌ No se pudo inicializar la base de datos")
        sys.exit(1)

if __name__ == "__main__":
    init_database()