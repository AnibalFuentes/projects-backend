from fastapi import APIRouter, Depends, HTTPException, Query, Path
from sqlalchemy.orm import Session
from typing import List, Optional, Dict, Any
from datetime import datetime

from app.database.connection import get_db
from app.services.project_service import ProjectService
from app.models.pydantic_models import ProjectCreate, ProjectResponse, ProjectClone
from app.patterns.prototype import initialize_templates

# Inicializar plantillas
initialize_templates()

router = APIRouter()

@router.post(
    "/projects", 
    response_model=ProjectResponse,
    summary="Crear proyecto personalizado",
    description="""
    Crea un proyecto completamente personalizado con todos sus componentes.
    
    **Características:**
    - Define tareas, recursos, timeline y presupuesto
    - Soporta tipos: design, development, video
    - Validación automática de datos
    - Estructura completa del proyecto
    
    **Flujo recomendado:** Usar cuando necesitas control total sobre la estructura del proyecto.
    """,
    response_description="Proyecto creado exitosamente con todos sus componentes"
)
def create_project(
    project_data: ProjectCreate, 
    db: Session = Depends(get_db)
):
    """
    Crea un nuevo proyecto con estructura personalizada.
    
    Args:
        project_data (ProjectCreate): Datos completos del proyecto incluyendo:
            - name: Nombre del proyecto
            - description: Descripción detallada
            - project_type: Tipo (design/development/video)
            - tasks: Lista de tareas del proyecto
            - resources: Recursos humanos/materiales
            - timeline: Cronograma y hitos
            - budget: Presupuesto y desglose de costos
    
    Returns:
        ProjectResponse: Proyecto creado con ID asignado
        
    Raises:
        HTTPException: Error 422 si los datos no pasan validación
    """
    service = ProjectService(db)
    project = service.create_project(project_data)
    return project


@router.post(
    "/projects/builder/{project_type}",
    response_model=ProjectResponse,
    summary="Crear proyecto con Builder Pattern",
    description="""
    Crea un proyecto usando el patrón Builder para construcción paso a paso.
    
    **Ventajas:**
    - Construcción automática de estructura básica
    - Configuración inteligente por tipo de proyecto
    - Menos código repetitivo
    - Configuraciones predefinidas
    
    **Tipos soportados:**
    - design: Proyectos de diseño gráfico/UI-UX
    - development: Proyectos de desarrollo de software  
    - video: Proyectos de producción audiovisual
    
    **Uso ideal:** Proyectos estándar que siguen patrones comunes.
    """,
    response_description="Proyecto creado con estructura automática del Builder"
)
def create_project_with_builder(
    project_type: str = Path(..., description="Tipo de proyecto: design, development, video"),
    name: str = Query(..., description="Nombre del proyecto"),
    db: Session = Depends(get_db)
):
    """
    Crea proyecto usando Builder pattern para construcción simplificada.
    
    Args:
        project_type (str): Tipo de proyecto (design/development/video)
        name (str): Nombre del proyecto
        db (Session): Sesión de base de datos
    
    Returns:
        ProjectResponse: Proyecto con estructura automática
        
    Raises:
        HTTPException: 400 si el tipo de proyecto no es válido
    """
    service = ProjectService(db)
    try:
        project = service.create_project_with_builder(name, project_type)
        return project
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))


@router.post(
    "/projects/template/{template_type}",
    response_model=ProjectResponse,
    summary="Crear proyecto desde plantilla predefinida",
    description="""
    Crea un proyecto usando plantillas preconfiguradas por el Director.
    
    **Plantillas disponibles:**
    - mobile_app: Desarrollo completo de aplicación móvil
    - website_redesign: Rediseño completo de sitio web
    
    **Características:**
    - Tareas predefinidas y estimadas
    - Recursos especializados asignados
    - Timeline realista
    - Presupuesto calculado automáticamente
    
    **Ejemplo mobile_app incluye:**
    - Análisis de requerimientos (40h)
    - Diseño UI/UX (60h) 
    - Desarrollo Frontend (120h)
    - Desarrollo Backend (80h)
    - Testing (40h)
    """,
    response_description="Proyecto creado desde plantilla preconfigurada"
)
def create_predefined_project(
    template_type: str = Path(..., description="Tipo de plantilla: mobile_app, website_redesign"),
    name: str = Query(..., description="Nombre personalizado para el proyecto"),
    db: Session = Depends(get_db)
):
    """
    Crea proyecto desde plantilla predefinida usando Director pattern.
    
    Args:
        template_type (str): Tipo de plantilla predefinida
        name (str): Nombre personalizado del proyecto
        db (Session): Sesión de base de datos
    
    Returns:
        ProjectResponse: Proyecto creado desde plantilla
        
    Raises:
        HTTPException: 400 si la plantilla no existe
    """
    service = ProjectService(db)
    try:
        project = service.create_predefined_project(template_type, name)
        return project
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))


@router.post(
    "/projects/from-template/{template_name}",
    response_model=ProjectResponse,
    summary="Crear proyecto desde plantilla Prototype",
    description="""
    Crea un proyecto clonando plantillas del registry Prototype.
    
    **Plantillas disponibles:**
    - mobile_app: Desarrollo aplicación móvil
    - website_redesign: Rediseño web
    - corporate_video: Producción video corporativo
    
    **Características:**
    - Clonación de plantillas base
    - Modificaciones personalizadas
    - Mantiene estructura consistente
    - Ideal para proyectos similares
    
    **Ejemplo de modificaciones:**
    ```json
    {
        "modifications": {
            "description": "Nueva descripción",
            "budget": {"total_amount": 20000},
            "timeline": {"end_date": "2024-12-31"}
        }
    }
    ```
    """,
    response_description="Proyecto creado por clonación de plantilla"
)
def create_from_template(
    template_name: str = Path(..., description="Nombre de plantilla: mobile_app, website_redesign, corporate_video"),
    custom_name: str = Query(..., description="Nombre personalizado para el nuevo proyecto"),
    modifications: Optional[Dict[str, Any]] = None,
    db: Session = Depends(get_db)
):
    """
    Crea proyecto clonando plantilla del registry Prototype.
    
    Args:
        template_name (str): Nombre de la plantilla a clonar
        custom_name (str): Nombre para el nuevo proyecto
        modifications (dict, optional): Modificaciones personalizadas
        db (Session): Sesión de base de datos
    
    Returns:
        ProjectResponse: Proyecto clonado y personalizado
        
    Raises:
        HTTPException: 400 si la plantilla no existe
    """
    service = ProjectService(db)
    try:
        project = service.create_from_template(template_name, custom_name, modifications)
        return project
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))


@router.post(
    "/projects/{project_id}/clone",
    response_model=ProjectResponse,
    summary="Clonar proyecto existente",
    description="""
    Crea una copia exacta de un proyecto existente usando Prototype pattern.
    
    **Características de la clonación:**
    - Copia todas las tareas (reseteadas a no completadas)
    - Duplica recursos (nuevas instancias)
    - Mantiene timeline original
    - Presupuesto resetado a 0 allocated
    - Nuevo ID y fechas de creación
    
    **Uso ideal:** Para crear variantes de proyectos existentes o reutilizar estructuras probadas.
    """,
    response_description="Proyecto clonado exitosamente"
)
def clone_project(
    project_id: int = Path(..., description="ID del proyecto a clonar", ge=1),
    clone_data: ProjectClone = None,
    db: Session = Depends(get_db)
):
    """
    Clona un proyecto existente creando una nueva instancia.
    
    Args:
        project_id (int): ID del proyecto original
        clone_data (ProjectClone): Datos para la clonación
        db (Session): Sesión de base de datos
    
    Returns:
        ProjectResponse: Nuevo proyecto clonado
        
    Raises:
        HTTPException: 404 si el proyecto original no existe
    """
    if clone_data is None:
        clone_data = ProjectClone(name=f"Proyecto Clonado {project_id}")
        
    service = ProjectService(db)
    try:
        project = service.clone_existing_project(project_id, clone_data)
        return project
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))


@router.get(
    "/projects",
    response_model=List[ProjectResponse],
    summary="Listar todos los proyectos",
    description="""
    Obtiene una lista completa de todos los proyectos en el sistema.
    
    **Información incluida:**
    - Datos básicos del proyecto
    - Todas las tareas con su estado
    - Recursos asignados
    - Timeline y presupuesto
    - Fechas de creación y actualización
    
    **Paginación:** Actualmente retorna todos los proyectos. En producción considerar paginación.
    """,
    response_description="Lista completa de proyectos"
)
def get_all_projects(db: Session = Depends(get_db)):
    """
    Obtiene todos los proyectos del sistema.
    
    Args:
        db (Session): Sesión de base de datos
    
    Returns:
        List[ProjectResponse]: Lista de todos los proyectos
    """
    service = ProjectService(db)
    projects = service.get_all_projects()
    return projects


@router.get(
    "/projects/{project_id}",
    response_model=ProjectResponse,
    summary="Obtener proyecto por ID",
    description="""
    Obtiene un proyecto específico por su ID con todos sus detalles.
    
    **Información retornada:**
    - Datos completos del proyecto
    - Lista de tareas con estimaciones
    - Recursos y costos asociados
    - Cronograma e hitos
    - Presupuesto y desglose
    
    **Uso típico:** Para visualizar detalles o editar proyectos existentes.
    """,
    response_description="Proyecto encontrado con todos sus componentes"
)
def get_project(
    project_id: int = Path(..., description="ID del proyecto a obtener", ge=1),
    db: Session = Depends(get_db)
):
    """
    Obtiene un proyecto específico por ID.
    
    Args:
        project_id (int): ID del proyecto a buscar
        db (Session): Sesión de base de datos
    
    Returns:
        ProjectResponse: Proyecto encontrado
        
    Raises:
        HTTPException: 404 si el proyecto no existe
    """
    service = ProjectService(db)
    project = service.get_project(project_id)
    if not project:
        raise HTTPException(status_code=404, detail="Proyecto no encontrado")
    return project


@router.delete(
    "/projects/{project_id}",
    summary="Eliminar proyecto",
    description="""
    Elimina permanentemente un proyecto y todos sus componentes relacionados.
    
    **Componentes eliminados:**
    - Proyecto principal
    - Todas las tareas asociadas
    - Timeline del proyecto
    - Presupuesto asignado
    - Relaciones con recursos
    
    **⚠️ Advertencia:** Esta acción no se puede deshacer.
    Los recursos no se eliminan ya que pueden estar asociados a otros proyectos.
    """,
    response_description="Proyecto eliminado exitosamente"
)
def delete_project(
    project_id: int = Path(..., description="ID del proyecto a eliminar", ge=1),
    db: Session = Depends(get_db)
):
    """
    Elimina un proyecto y sus componentes.
    
    Args:
        project_id (int): ID del proyecto a eliminar
        db (Session): Sesión de base de datos
    
    Returns:
        dict: Mensaje de confirmación
        
    Raises:
        HTTPException: 404 si el proyecto no existe
    """
    service = ProjectService(db)
    success = service.delete_project(project_id)
    if not success:
        raise HTTPException(status_code=404, detail="Proyecto no encontrado")
    return {"message": "Proyecto eliminado correctamente"}


@router.get(
    "/templates",
    summary="Listar plantillas disponibles",
    description="""
    Obtiene todas las plantillas predefinidas disponibles en el sistema.
    
    **Plantillas incluidas:**
    - mobile_app: Desarrollo aplicación móvil completa
    - website_redesign: Rediseño de sitio web
    - corporate_video: Producción video corporativo
    
    **Uso:** Consultar antes de usar endpoints de plantillas para conocer opciones disponibles.
    """,
    response_description="Diccionario de plantillas disponibles"
)
def get_available_templates():
    """
    Lista todas las plantillas predefinidas del sistema.
    
    Returns:
        Dict[str, str]: Diccionario con nombre y descripción de plantillas
    """
    service = ProjectService(None)  # No necesita DB para esto
    return service.get_available_templates()