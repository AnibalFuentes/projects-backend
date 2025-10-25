from typing import List, Optional
from datetime import datetime, timedelta
from app.patterns.abstract_factory import ProjectFactoryProducer
from app.models.pydantic_models import ProjectCreate, TaskBase, ResourceBase, TimelineBase, BudgetBase

class ProjectBuilder:
    """Builder para construir proyectos complejos paso a paso"""
    
    def __init__(self, name: str, project_type: str):
        self.name = name
        self.project_type = project_type
        self.factory = ProjectFactoryProducer.get_factory(project_type)
        
        self._description: Optional[str] = None
        self._tasks: List[TaskBase] = []
        self._resources: List[ResourceBase] = []
        self._timeline: Optional[TimelineBase] = None
        self._budget: Optional[BudgetBase] = None
    
    def set_description(self, description: str) -> 'ProjectBuilder':
        self._description = description
        return self
    
    def add_task(self, title: str, description: str, estimated_hours: float = 0.0) -> 'ProjectBuilder':
        task = self.factory.create_task(title, description, estimated_hours)
        self._tasks.append(task)
        return self
    
    def add_resource(self, name: str, hourly_rate: float, description: str = None) -> 'ProjectBuilder':
        resource = self.factory.create_resource(name, hourly_rate, description)
        self._resources.append(resource)
        return self
    
    def set_timeline(self, start_date: datetime = None, end_date: datetime = None) -> 'ProjectBuilder':
        self._timeline = self.factory.create_timeline(start_date, end_date)
        return self
    
    def set_budget(self, total_amount: float, currency: str = 'USD') -> 'ProjectBuilder':
        self._budget = self.factory.create_budget(total_amount, currency)
        return self
    
    def build(self) -> ProjectCreate:
        """Construye y retorna el proyecto completo"""
        if not self._timeline:
            self._timeline = self.factory.create_timeline()
        
        if not self._budget:
            # Calcular budget basado en recursos
            total_hours = sum(task.estimated_hours for task in self._tasks)
            resource_costs = sum(resource.hourly_rate * total_hours * 0.1 for resource in self._resources)
            total_amount = total_hours * 50 + resource_costs  # $50 hora base + recursos
            self._budget = self.factory.create_budget(total_amount)
        
        return ProjectCreate(
            name=self.name,
            description=self._description or f"Proyecto {self.project_type} - {self.name}",
            project_type=self.project_type,
            tasks=self._tasks,
            resources=self._resources,
            timeline=self._timeline,
            budget=self._budget
        )

class ProjectDirector:
    """Director para crear proyectos preconfigurados usando el Builder"""
    
    @staticmethod
    def create_mobile_app_project(name: str) -> ProjectCreate:
        """Crea un proyecto de desarrollo móvil preconfigurado"""
        start_date = datetime.now()
        end_date = start_date + timedelta(days=60)
        
        builder = ProjectBuilder(name, "development")
        return (builder
                .set_description(f"Desarrollo de aplicación móvil: {name}")
                .add_task("Análisis de requerimientos", "Definir funcionalidades y especificaciones", 40)
                .add_task("Diseño UI/UX", "Crear interfaces de usuario", 60)
                .add_task("Desarrollo Frontend", "Implementar interfaces con Flutter", 120)
                .add_task("Desarrollo Backend", "API y base de datos", 80)
                .add_task("Testing", "Pruebas de funcionalidad", 40)
                .add_resource("Desarrollador Flutter", 75.0, "Experto en desarrollo móvil")
                .add_resource("Backend Developer", 70.0, "Experto en APIs")
                .add_resource("Diseñador UI/UX", 60.0, "Diseño de interfaces")
                .set_timeline(start_date, end_date)
                .set_budget(25000.0)
                .build())
    
    @staticmethod
    def create_website_redesign_project(name: str) -> ProjectCreate:
        """Crea un proyecto de redesign de website preconfigurado"""
        start_date = datetime.now()
        end_date = start_date + timedelta(days=30)
        
        builder = ProjectBuilder(name, "design")
        return (builder
                .set_description(f"Rediseño completo de website: {name}")
                .add_task("Research competitivo", "Analizar sitios web de la competencia", 20)
                .add_task("Wireframes", "Estructura básica del sitio", 30)
                .add_task("Diseño visual", "Crear mockups y estilo visual", 50)
                .add_task("Prototipo interactivo", "Prototipo en Figma", 25)
                .add_resource("Diseñador Senior", 65.0, "Especialista en UI/UX")
                .add_resource("Research Specialist", 45.0, "Investigación de mercado")
                .set_timeline(start_date, end_date)
                .set_budget(12000.0)
                .build())