from abc import ABC, abstractmethod
from typing import Dict, Any, Optional
from copy import deepcopy
from datetime import datetime, timedelta
from app.models.pydantic_models import ProjectCreate, TaskBase, ResourceBase, TimelineBase, BudgetBase

class ProjectPrototype(ABC):
    """Interface Prototype para clonación de proyectos"""
    
    @abstractmethod
    def clone(self) -> 'ProjectPrototype':
        pass
    
    @abstractmethod
    def clone_with_modifications(self, modifications: Dict[str, Any]) -> 'ProjectPrototype':
        pass

class ProjectPrototypeRegistry:
    """Registry para almacenar y gestionar prototipos de proyectos"""
    
    _templates: Dict[str, ProjectCreate] = {}
    
    @classmethod
    def register_template(cls, name: str, template: ProjectCreate):
        cls._templates[name] = template
    
    @classmethod
    def get_template(cls, name: str) -> ProjectCreate:
        template = cls._templates.get(name)
        if not template:
            raise ValueError(f"Plantilla '{name}' no encontrada")
        return template
    
    @classmethod
    def get_customized_template(cls, name: str, modifications: Dict[str, Any]) -> ProjectCreate:
        template = cls.get_template(name)
        return cls._apply_modifications(template, modifications)
    
    @classmethod
    def _apply_modifications(cls, project: ProjectCreate, modifications: Dict[str, Any]) -> ProjectCreate:
        """Aplica modificaciones a un proyecto para crear una versión personalizada"""
        project_dict = project.model_dump()
        
        # Aplicar modificaciones recursivamente
        for key, value in modifications.items():
            if key in project_dict:
                if isinstance(value, dict) and isinstance(project_dict[key], dict):
                    project_dict[key].update(value)
                else:
                    project_dict[key] = value
        
        return ProjectCreate(**project_dict)
    
    @classmethod
    def list_templates(cls) -> Dict[str, str]:
        return {name: template.description for name, template in cls._templates.items()}

# Implementación concreta del Prototype
class CloneableProject(ProjectPrototype):
    """Proyecto que puede ser clonado usando el patrón Prototype"""
    
    def __init__(self, project_data: ProjectCreate):
        self.project_data = project_data
    
    def clone(self) -> 'CloneableProject':
        """Clona el proyecto con un nombre modificado"""
        cloned_data = self.project_data.model_copy()
        cloned_data.name = f"{cloned_data.name} (Copia)"
        return CloneableProject(cloned_data)
    
    def clone_with_modifications(self, modifications: Dict[str, Any]) -> 'CloneableProject':
        """Clona el proyecto aplicando modificaciones específicas"""
        cloned_data = self.project_data.model_copy()
        
        # Aplicar modificaciones
        for key, value in modifications.items():
            if hasattr(cloned_data, key):
                if key == 'name':
                    setattr(cloned_data, key, value)
                elif key == 'description':
                    setattr(cloned_data, key, value)
                elif key == 'tasks' and isinstance(value, list):
                    cloned_data.tasks = [TaskBase(**task) for task in value]
                elif key == 'resources' and isinstance(value, list):
                    cloned_data.resources = [ResourceBase(**resource) for resource in value]
        
        return CloneableProject(cloned_data)

# Inicializar plantillas predefinidas
def initialize_templates():
    from app.patterns.builder import ProjectDirector
    from app.patterns.abstract_factory import VideoProjectFactory
    
    # Fechas por defecto para las plantillas
    default_start = datetime.now()
    default_end = default_start + timedelta(days=30)
    
    # Plantilla de app móvil
    mobile_app_template = ProjectDirector.create_mobile_app_project("Plantilla App Móvil")
    ProjectPrototypeRegistry.register_template("mobile_app", mobile_app_template)
    
    # Plantilla de redesign
    website_template = ProjectDirector.create_website_redesign_project("Plantilla Redesign Web")
    ProjectPrototypeRegistry.register_template("website_redesign", website_template)
    
    # Plantilla de video corporativo
    video_factory = VideoProjectFactory()
    video_template = ProjectCreate(
        name="Plantilla Video Corporativo",
        description="Producción de video corporativo estándar",
        project_type="video",
        tasks=[
            video_factory.create_task("Pre-producción", "Guión y planificación", 40),
            video_factory.create_task("Grabación", "Filmación en locación", 30),
            video_factory.create_task("Edición", "Post-producción y efectos", 50)
        ],
        resources=[
            video_factory.create_resource("Director", 100.0),
            video_factory.create_resource("Camarógrafo", 80.0),
            video_factory.create_resource("Editor", 70.0)
        ],
        timeline=video_factory.create_timeline(
            start_date=default_start,
            end_date=default_end
        ),
        budget=video_factory.create_budget(15000.0)
    )
    ProjectPrototypeRegistry.register_template("corporate_video", video_template)
    
    print("✅ Plantillas inicializadas correctamente")