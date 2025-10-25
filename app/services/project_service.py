from typing import List, Optional
from sqlalchemy.orm import Session
from app.repositories.project_repository import ProjectRepository
from app.models.database_models import ProjectDB
from app.models.pydantic_models import ProjectCreate, ProjectResponse, ProjectClone
from app.patterns.builder import ProjectBuilder, ProjectDirector
from app.patterns.prototype import ProjectPrototypeRegistry  # Solo este import

class ProjectService:
    def __init__(self, db: Session):
        self.repository = ProjectRepository(db)
    
    def create_project(self, project_data: ProjectCreate) -> ProjectDB:
        return self.repository.create_project(project_data)
    
    def create_project_with_builder(self, name: str, project_type: str) -> ProjectDB:
        """Crea un proyecto usando el Builder pattern"""
        builder = ProjectBuilder(name, project_type)
        
        # Agregar configuración básica según el tipo de proyecto
        if project_type == "design":
            builder.add_task("Diseño inicial", "Conceptos y propuestas iniciales", 20)
            builder.add_resource("Diseñador", 60.0, "Diseñador principal")
        elif project_type == "development":
            builder.add_task("Setup proyecto", "Configuración inicial del proyecto", 10)
            builder.add_resource("Desarrollador", 70.0, "Desarrollador principal")
        elif project_type == "video":
            builder.add_task("Pre-producción", "Planificación y guión", 25)
            builder.add_resource("Productor", 80.0, "Productor general")
        
        project_data = builder.build()
        return self.repository.create_project(project_data)
    
    def create_predefined_project(self, template_type: str, name: str) -> ProjectDB:
        """Crea un proyecto predefinido usando el Director"""
        if template_type == "mobile_app":
            project_data = ProjectDirector.create_mobile_app_project(name)
        elif template_type == "website_redesign":
            project_data = ProjectDirector.create_website_redesign_project(name)
        elif template_type == "corporate_video":
            project_data = ProjectDirector.create_corporate_video_project(name)
        else:
            raise ValueError(f"Tipo de plantilla no soportado: {template_type}")
        
        return self.repository.create_project(project_data)
    
    def create_from_template(self, template_name: str, custom_name: str, modifications: dict = None) -> ProjectDB:
        """Crea un proyecto desde una plantilla usando Prototype pattern"""
        project_data = ProjectPrototypeRegistry.get_customized_template(
            template_name, 
            modifications or {}
        )
        project_data.name = custom_name
        return self.repository.create_project(project_data)
    
    def clone_existing_project(self, project_id: int, clone_data: ProjectClone) -> ProjectDB:
        """Clona un proyecto existente"""
        original_project = self.repository.get_project(project_id)
        if not original_project:
            raise ValueError(f"Proyecto con ID {project_id} no encontrado")
        
        return self.repository.clone_project(original_project, clone_data.name)
    
    def get_project(self, project_id: int) -> Optional[ProjectDB]:
        return self.repository.get_project(project_id)
    
    def get_all_projects(self) -> List[ProjectDB]:
        return self.repository.get_all_projects()
    
    def delete_project(self, project_id: int) -> bool:
        return self.repository.delete_project(project_id)
    
    def get_available_templates(self):
        """Retorna las plantillas disponibles"""
        return ProjectPrototypeRegistry.list_templates()