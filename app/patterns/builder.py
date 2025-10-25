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
        # Timeline por defecto si no se estableció
        if not self._timeline:
            self._timeline = self.factory.create_timeline()
        
        # Budget por defecto si no se estableció - CALCULAR CORRECTAMENTE
        if not self._budget:
            # Calcular budget basado en tareas y recursos
            total_task_hours = sum(task.estimated_hours for task in self._tasks)
            avg_hourly_rate = 50.0  # Tarifa base por defecto
            
            # Si hay recursos, calcular tasa promedio
            if self._resources:
                avg_hourly_rate = sum(resource.hourly_rate for resource in self._resources) / len(self._resources)
            
            # Calcular monto total razonable
            if total_task_hours > 0:
                total_amount = total_task_hours * avg_hourly_rate
            else:
                # Si no hay tareas, usar un presupuesto base según el tipo de proyecto
                base_budgets = {
                    "design": 5000.0,
                    "development": 15000.0,
                    "video": 10000.0
                }
                total_amount = base_budgets.get(self.project_type, 10000.0)
            
            # Asegurar que sea mayor a 0
            total_amount = max(total_amount, 1000.0)  # Mínimo $1000
            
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
    
    @staticmethod
    def create_corporate_video_project(name: str) -> ProjectCreate:
        """Crea un proyecto de video corporativo preconfigurado"""
        start_date = datetime.now()
        end_date = start_date + timedelta(days=45)
        
        builder = ProjectBuilder(name, "video")
        return (builder
                .set_description(f"Producción de video corporativo: {name}")
                .add_task("Pre-producción", "Guión y planificación", 40)
                .add_task("Grabación", "Filmación en locación", 30)
                .add_task("Edición", "Post-producción y efectos", 50)
                .add_resource("Director", 100.0, "Dirección creativa")
                .add_resource("Camarógrafo", 80.0, "Operador de cámara")
                .add_resource("Editor", 70.0, "Edición y post-producción")
                .set_timeline(start_date, end_date)
                .set_budget(15000.0)
                .build())