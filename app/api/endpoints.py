from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from app.database.connection import get_db
from app.services.project_service import ProjectService
from app.models.pydantic_models import ProjectCreate, ProjectResponse, ProjectClone
from app.patterns.prototype import initialize_templates

# Inicializar plantillas
initialize_templates()

router = APIRouter()

@router.post("/projects", response_model=ProjectResponse)
def create_project(project_data: ProjectCreate, db: Session = Depends(get_db)):
    service = ProjectService(db)
    project = service.create_project(project_data)
    return project

@router.post("/projects/builder/{project_type}")
def create_project_with_builder(name: str, project_type: str, db: Session = Depends(get_db)):
    service = ProjectService(db)
    project = service.create_project_with_builder(name, project_type)
    return project

@router.post("/projects/template/{template_type}")
def create_predefined_project(template_type: str, name: str, db: Session = Depends(get_db)):
    service = ProjectService(db)
    try:
        project = service.create_predefined_project(template_type, name)
        return project
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))

@router.post("/projects/from-template/{template_name}")
def create_from_template(template_name: str, custom_name: str, modifications: dict = None, db: Session = Depends(get_db)):
    service = ProjectService(db)
    try:
        project = service.create_from_template(template_name, custom_name, modifications)
        return project
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))

@router.post("/projects/{project_id}/clone")
def clone_project(project_id: int, clone_data: ProjectClone, db: Session = Depends(get_db)):
    service = ProjectService(db)
    try:
        project = service.clone_existing_project(project_id, clone_data)
        return project
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))

@router.get("/projects", response_model=List[ProjectResponse])
def get_all_projects(db: Session = Depends(get_db)):
    service = ProjectService(db)
    projects = service.get_all_projects()
    return projects

@router.get("/projects/{project_id}", response_model=ProjectResponse)
def get_project(project_id: int, db: Session = Depends(get_db)):
    service = ProjectService(db)
    project = service.get_project(project_id)
    if not project:
        raise HTTPException(status_code=404, detail="Proyecto no encontrado")
    return project

@router.delete("/projects/{project_id}")
def delete_project(project_id: int, db: Session = Depends(get_db)):
    service = ProjectService(db)
    success = service.delete_project(project_id)
    if not success:
        raise HTTPException(status_code=404, detail="Proyecto no encontrado")
    return {"message": "Proyecto eliminado correctamente"}

@router.get("/templates")
def get_available_templates():
    service = ProjectService(None)  # No necesita DB para esto
    return service.get_available_templates()