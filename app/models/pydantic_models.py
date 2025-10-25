from pydantic import BaseModel, Field
from typing import List, Optional, Dict, Any
from datetime import datetime

# Schemas base con documentación
class TaskBase(BaseModel):
    """Modelo base para tareas de proyecto"""
    title: str = Field(..., description="Título de la tarea", min_length=1, max_length=255)
    description: str = Field(..., description="Descripción detallada de la tarea")
    task_type: str = Field(..., description="Tipo de tarea específica del proyecto")
    estimated_hours: float = Field(0.0, description="Horas estimadas para completar", ge=0.0)

    class Config:
        json_schema_extra = {
            "example": {
                "title": "Diseño de Interfaces",
                "description": "Crear mockups y prototipos interactivos",
                "task_type": "design_task",
                "estimated_hours": 40.0
            }
        }

class ResourceBase(BaseModel):
    """Modelo base para recursos del proyecto"""
    name: str = Field(..., description="Nombre del recurso", min_length=1, max_length=255)
    resource_type: str = Field(..., description="Tipo de recurso específico del proyecto")
    hourly_rate: float = Field(..., description="Costo por hora del recurso", gt=0.0)
    description: Optional[str] = Field(None, description="Descripción adicional del recurso")

    class Config:
        json_schema_extra = {
            "example": {
                "name": "Diseñador Senior UI/UX",
                "resource_type": "design_resource",
                "hourly_rate": 65.0,
                "description": "Especialista en diseño de interfaces y experiencia de usuario"
            }
        }

class TimelineBase(BaseModel):
    """Modelo base para timeline del proyecto"""
    start_date: datetime = Field(..., description="Fecha de inicio del proyecto")
    end_date: Optional[datetime] = Field(None, description="Fecha estimada de finalización")
    timeline_type: str = Field(..., description="Tipo de timeline específico del proyecto")
    milestones: Optional[Dict[str, Any]] = Field(None, description="Hitos importantes del proyecto")

    class Config:
        json_schema_extra = {
            "example": {
                "start_date": "2024-01-15T00:00:00",
                "end_date": "2024-03-15T00:00:00",
                "timeline_type": "development_timeline",
                "milestones": {
                    "planning": "2024-01-20",
                    "development": "2024-02-15",
                    "testing": "2024-03-01"
                }
            }
        }

class BudgetBase(BaseModel):
    """Modelo base para presupuesto del proyecto"""
    total_amount: float = Field(..., description="Monto total del presupuesto", gt=0.0)
    currency: str = Field('USD', description="Moneda del presupuesto", min_length=3, max_length=3)
    budget_type: str = Field(..., description="Tipo de presupuesto específico del proyecto")
    cost_breakdown: Optional[Dict[str, Any]] = Field(None, description="Desglose detallado de costos")

    class Config:
        json_schema_extra = {
            "example": {
                "total_amount": 15000.0,
                "currency": "USD",
                "budget_type": "development_budget",
                "cost_breakdown": {
                    "development": 9000.0,
                    "design": 3000.0,
                    "testing": 2000.0,
                    "deployment": 1000.0
                }
            }
        }

# Schemas para requests con documentación
class ProjectCreate(BaseModel):
    """Modelo para creación de proyectos"""
    name: str = Field(..., description="Nombre del proyecto", min_length=1, max_length=255)
    description: str = Field(..., description="Descripción detallada del proyecto")
    project_type: str = Field(..., description="Tipo de proyecto: design, development, video")
    tasks: List[TaskBase] = Field(..., description="Lista de tareas del proyecto")
    resources: List[ResourceBase] = Field(..., description="Recursos asignados al proyecto")
    timeline: TimelineBase = Field(..., description="Cronograma del proyecto")
    budget: BudgetBase = Field(..., description="Presupuesto del proyecto")

    class Config:
        json_schema_extra = {
            "example": {
                "name": "App Móvil Finanzas Personales",
                "description": "Aplicación móvil para gestión de finanzas personales con Flutter",
                "project_type": "development",
                "tasks": [
                    {
                        "title": "Desarrollo Frontend",
                        "description": "Implementar interfaz de usuario con Flutter",
                        "task_type": "development_task",
                        "estimated_hours": 120.0
                    }
                ],
                "resources": [
                    {
                        "name": "Desarrollador Flutter",
                        "resource_type": "development_resource",
                        "hourly_rate": 75.0,
                        "description": "Experto en desarrollo móvil con Flutter"
                    }
                ],
                "timeline": {
                    "start_date": "2024-01-20T00:00:00",
                    "end_date": "2024-03-20T00:00:00",
                    "timeline_type": "development_timeline",
                    "milestones": {
                        "planning": "2024-01-25",
                        "development": "2024-02-28",
                        "testing": "2024-03-15"
                    }
                },
                "budget": {
                    "total_amount": 15000.0,
                    "currency": "USD",
                    "budget_type": "development_budget",
                    "cost_breakdown": {
                        "development": 9000.0,
                        "design": 3000.0,
                        "testing": 2000.0,
                        "deployment": 1000.0
                    }
                }
            }
        }

class ProjectClone(BaseModel):
    """Modelo para clonación de proyectos"""
    name: str = Field(..., description="Nombre para el nuevo proyecto clonado", min_length=1, max_length=255)

    class Config:
        json_schema_extra = {
            "example": {
                "name": "Mi Proyecto Clonado"
            }
        }

# Schemas para responses
class TaskResponse(TaskBase):
    """Modelo de respuesta para tareas"""
    id: int = Field(..., description="ID único de la tarea")
    is_completed: bool = Field(..., description="Estado de completado de la tarea")

    class Config:
        from_attributes = True

class ResourceResponse(ResourceBase):
    """Modelo de respuesta para recursos"""
    id: int = Field(..., description="ID único del recurso")

    class Config:
        from_attributes = True

class TimelineResponse(TimelineBase):
    """Modelo de respuesta para timeline"""
    id: int = Field(..., description="ID único del timeline")

    class Config:
        from_attributes = True

class BudgetResponse(BudgetBase):
    """Modelo de respuesta para presupuesto"""
    id: int = Field(..., description="ID único del presupuesto")
    allocated_amount: float = Field(..., description="Monto ya asignado del presupuesto")

    class Config:
        from_attributes = True

class ProjectResponse(BaseModel):
    """Modelo de respuesta completo para proyectos"""
    id: int = Field(..., description="ID único del proyecto")
    name: str = Field(..., description="Nombre del proyecto")
    description: str = Field(..., description="Descripción del proyecto")
    project_type: str = Field(..., description="Tipo de proyecto")
    status: str = Field(..., description="Estado actual del proyecto")
    created_at: datetime = Field(..., description="Fecha de creación del proyecto")
    tasks: List[TaskResponse] = Field(..., description="Tareas del proyecto")
    resources: List[ResourceResponse] = Field(..., description="Recursos del proyecto")
    timeline: TimelineResponse = Field(..., description="Timeline del proyecto")
    budget: BudgetResponse = Field(..., description="Presupuesto del proyecto")

    class Config:
        from_attributes = True