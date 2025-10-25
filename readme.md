# 🚀 Creative Project Manager API

Backend para gestión de proyectos creativos implementando patrones de diseño: **Abstract Factory**, **Builder** y **Prototype**.

## 📋 Características

- ✅ **Abstract Factory**: Creación de familias de objetos para diferentes tipos de proyectos
- ✅ **Builder**: Construcción paso a paso de proyectos complejos
- ✅ **Prototype**: Clonación de proyectos y plantillas
- ✅ **FastAPI**: API moderna con documentación automática
- ✅ **PostgreSQL**: Base de datos robusta y escalable
- ✅ **SQLAlchemy**: ORM para operaciones de base de datos

## 🛠️ Instalación y Configuración

### Prerrequisitos
- Python 3.11+
- PostgreSQL 15+
- Docker (opcional)

### 1. Clonar y Configurar

```bash
# Crear entorno virtual
python -m venv venv
source venv/bin/activate  # Linux/Mac
# o
venv\Scripts\activate     # Windows

# Instalar dependencias
pip install -r requirements.txt
```

### 2. Configurar Base de Datos

```bash
# Opción A: Usar Docker (recomendado)
docker-compose up -d postgres

# Opción B: PostgreSQL local
# Crear base de datos manualmente:
# createdb creative_projects
```

### 3. Configurar Variables de Entorno

Crear archivo `.env`:
```env
DATABASE_URL=postgresql://postgres:password@localhost:5432/creative_projects
DEBUG=True
```

### 4. Inicializar Base de Datos

```bash
python scripts/init_db.py
```

### 5. Ejecutar la Aplicación

```bash
uvicorn app.main:app --reload
```

La API estará disponible en: http://localhost:8000

## 📚 Documentación de la API

- **Swagger UI**: http://localhost:8000/docs
- **Redoc**: http://localhost:8000/redoc
- **Health Check**: http://localhost:8000/health

## 🎯 Endpoints Principales

### Proyectos

| Método | Endpoint | Descripción |
|--------|----------|-------------|
| `GET` | `/api/v1/projects` | Listar todos los proyectos |
| `GET` | `/api/v1/projects/{id}` | Obtener proyecto por ID |
| `POST` | `/api/v1/projects` | Crear proyecto personalizado |
| `DELETE` | `/api/v1/projects/{id}` | Eliminar proyecto |

### Builder Pattern

| Método | Endpoint | Descripción |
|--------|----------|-------------|
| `POST` | `/api/v1/projects/builder/{project_type}` | Crear proyecto usando Builder |
| `POST` | `/api/v1/projects/template/{template_type}` | Crear proyecto predefinido |

### Prototype Pattern

| Método | Endpoint | Descripción |
|--------|----------|-------------|
| `POST` | `/api/v1/projects/from-template/{template_name}` | Crear desde plantilla |
| `POST` | `/api/v1/projects/{id}/clone` | Clonar proyecto existente |
| `GET` | `/api/v1/templates` | Listar plantillas disponibles |

## 🏗️ Uso de los Patrones de Diseño

### 1. Abstract Factory

Crea familias de objetos consistentes para diferentes tipos de proyectos:

```python
# Uso interno del sistema
factory = ProjectFactoryProducer.get_factory("design")
task = factory.create_task("Diseño UI", "Interfaz de usuario")
resource = factory.create_resource("Diseñador", 65.0)
```

### 2. Builder Pattern

Construye proyectos complejos paso a paso:

```python
# Ejemplo de uso
project = (ProjectBuilder("Mi App Móvil", "development")
          .set_description("Aplicación para gestión de tareas")
          .add_task("Desarrollo Frontend", "Interfaz Flutter", 80)
          .add_resource("Desarrollador Flutter", 75.0)
          .set_budget(15000.0)
          .build())
```

### 3. Prototype Pattern

Clona proyectos existentes y plantillas:

```python
# Clonar proyecto existente
cloned_project = service.clone_existing_project(original_id, "Nuevo Proyecto")

# Crear desde plantilla
project = service.create_from_template("mobile_app", "Mi Nueva App")
```

## 📝 Ejemplos de Uso

### Crear Proyecto Personalizado

```bash
curl -X POST "http://localhost:8000/api/v1/projects" \
  -H "Content-Type: application/json" \
  -d '{
    "name": "Mi Proyecto Diseño",
    "description": "Diseño de identidad corporativa",
    "project_type": "design",
    "tasks": [
      {
        "title": "Research",
        "description": "Investigación de mercado",
        "task_type": "design_task",
        "estimated_hours": 20
      }
    ],
    "resources": [
      {
        "name": "Diseñador Senior",
        "resource_type": "design_resource",
        "hourly_rate": 65.0
      }
    ],
    "timeline": {
      "start_date": "2024-01-15T00:00:00",
      "end_date": "2024-02-15T00:00:00",
      "timeline_type": "design_timeline",
      "milestones": {"diseño": "2024-01-30"}
    },
    "budget": {
      "total_amount": 5000.0,
      "currency": "USD",
      "budget_type": "design_budget"
    }
  }'
```

### Crear Proyecto con Builder

```bash
curl -X POST "http://localhost:8000/api/v1/projects/builder/development?name=Mi%20App%20Nueva"
```

### Crear desde Plantilla Predefinida

```bash
curl -X POST "http://localhost:8000/api/v1/projects/template/mobile_app?name=Mi%20App%20Móvil"
```

### Clonar Proyecto Existente

```bash
curl -X POST "http://localhost:8000/api/v1/projects/1/clone" \
  -H "Content-Type: application/json" \
  -d '{
    "name": "Proyecto Clonado"
  }'
```

### Listar Proyectos

```bash
curl "http://localhost:8000/api/v1/projects"
```

## 🗃️ Tipos de Proyectos Soportados

- **`design`**: Proyectos de diseño gráfico y UI/UX
- **`development`**: Proyectos de desarrollo de software
- **`video`**: Proyectos de producción audiovisual

## 🎨 Plantillas Disponibles

- **`mobile_app`**: Desarrollo de aplicación móvil completa
- **`website_redesign`**: Rediseño de sitio web
- **`corporate_video`**: Producción de video corporativo

## 🐳 Docker Support

### Ejecutar con Docker Compose

```bash
# Ejecutar todo (PostgreSQL + API)
docker-compose up -d

# Solo PostgreSQL
docker-compose up -d postgres

# Ver logs
docker-compose logs -f app
```

### Build de la Imagen

```bash
docker build -t creative-project-api .
docker run -p 8000:8000 creative-project-api
```

## 🧪 Testing

```bash
# Health check
curl http://localhost:8000/health

# Listar plantillas
curl http://localhost:8000/api/v1/templates

# Ver documentación
# http://localhost:8000/docs
```

## 📊 Estructura de la Base de Datos

```
projects
├── tasks
├── resources
├── timelines
└── budgets
```

## 🔧 Desarrollo

### Estructura del Proyecto

```
app/
├── patterns/          # Patrones de diseño
├── models/           # Modelos DB y Pydantic
├── database/         # Configuración DB
├── repositories/     # Acceso a datos
├── services/         # Lógica de negocio
└── api/             # Endpoints FastAPI
```

### Agregar Nuevo Tipo de Proyecto

1. Crear nueva Factory en `abstract_factory.py`
2. Agregar al `ProjectFactoryProducer`
3. Crear plantillas en `prototype.py`

### Ejecutar en Producción

```bash
uvicorn app.main:app --host 0.0.0.0 --port 8000 --workers 4
```

## 🤝 Contribución

1. Fork el proyecto
2. Crear feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit cambios (`git commit -m 'Add AmazingFeature'`)
4. Push al branch (`git push origin feature/AmazingFeature`)
5. Abrir Pull Request

## 📄 Licencia

Distribuido bajo MIT License.

## 🆘 Soporte

Si encuentras problemas:

1. Verificar que PostgreSQL esté ejecutándose
2. Revisar logs de la aplicación
3. Validar variables de entorno en `.env`
4. Probar conexión a BD: `python scripts/init_db.py`

---

**¡Listo para gestionar tus proyectos creativos! 🎉**