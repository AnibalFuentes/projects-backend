from abc import ABC, abstractmethod
from datetime import datetime, timedelta
from typing import Dict, Any
from app.models.pydantic_models import TaskBase, ResourceBase, TimelineBase, BudgetBase

class ProjectFactory(ABC):
    """Abstract Factory para crear familias de objetos relacionados con proyectos"""
    
    @abstractmethod
    def create_task(self, title: str, description: str, estimated_hours: float = 0.0) -> TaskBase:
        pass
    
    @abstractmethod
    def create_resource(self, name: str, hourly_rate: float, description: str = None) -> ResourceBase:
        pass
    
    @abstractmethod
    def create_timeline(self, start_date: datetime = None, end_date: datetime = None) -> TimelineBase:
        pass
    
    @abstractmethod
    def create_budget(self, total_amount: float, currency: str = 'USD') -> BudgetBase:
        pass

class DesignProjectFactory(ProjectFactory):
    def create_task(self, title: str, description: str, estimated_hours: float = 0.0) -> TaskBase:
        return TaskBase(
            title=title,
            description=description,
            task_type="design_task",
            estimated_hours=estimated_hours
        )
    
    def create_resource(self, name: str, hourly_rate: float, description: str = None) -> ResourceBase:
        return ResourceBase(
            name=name,
            resource_type="design_resource",
            hourly_rate=hourly_rate,
            description=description or "Recurso de diseño"
        )
    
    def create_timeline(self, start_date: datetime = None, end_date: datetime = None) -> TimelineBase:
        # Proporcionar fechas por defecto si no se especifican
        if start_date is None:
            start_date = datetime.now()
        if end_date is None:
            end_date = start_date + timedelta(days=30)
            
        return TimelineBase(
            start_date=start_date,
            end_date=end_date,
            timeline_type="design_timeline",
            milestones={
                "research": start_date,
                "wireframes": None,
                "mockups": None,
                "final_delivery": end_date
            }
        )
    
    def create_budget(self, total_amount: float, currency: str = 'USD') -> BudgetBase:
        return BudgetBase(
            total_amount=total_amount,
            currency=currency,
            budget_type="design_budget",
            cost_breakdown={
                "design_work": total_amount * 0.7,
                "software_tools": total_amount * 0.2,
                "revisions": total_amount * 0.1
            }
        )

class DevelopmentProjectFactory(ProjectFactory):
    def create_task(self, title: str, description: str, estimated_hours: float = 0.0) -> TaskBase:
        return TaskBase(
            title=title,
            description=description,
            task_type="development_task",
            estimated_hours=estimated_hours
        )
    
    def create_resource(self, name: str, hourly_rate: float, description: str = None) -> ResourceBase:
        return ResourceBase(
            name=name,
            resource_type="development_resource",
            hourly_rate=hourly_rate,
            description=description or "Recurso de desarrollo"
        )
    
    def create_timeline(self, start_date: datetime = None, end_date: datetime = None) -> TimelineBase:
        # Proporcionar fechas por defecto si no se especifican
        if start_date is None:
            start_date = datetime.now()
        if end_date is None:
            end_date = start_date + timedelta(days=60)
            
        return TimelineBase(
            start_date=start_date,
            end_date=end_date,
            timeline_type="development_timeline",
            milestones={
                "planning": start_date,
                "development": None,
                "testing": None,
                "deployment": end_date
            }
        )
    
    def create_budget(self, total_amount: float, currency: str = 'USD') -> BudgetBase:
        return BudgetBase(
            total_amount=total_amount,
            currency=currency,
            budget_type="development_budget",
            cost_breakdown={
                "development": total_amount * 0.6,
                "testing": total_amount * 0.2,
                "deployment": total_amount * 0.1,
                "maintenance": total_amount * 0.1
            }
        )

class VideoProjectFactory(ProjectFactory):
    def create_task(self, title: str, description: str, estimated_hours: float = 0.0) -> TaskBase:
        return TaskBase(
            title=title,
            description=description,
            task_type="video_task",
            estimated_hours=estimated_hours
        )
    
    def create_resource(self, name: str, hourly_rate: float, description: str = None) -> ResourceBase:
        return ResourceBase(
            name=name,
            resource_type="video_resource",
            hourly_rate=hourly_rate,
            description=description or "Recurso de video"
        )
    
    def create_timeline(self, start_date: datetime = None, end_date: datetime = None) -> TimelineBase:
        # Proporcionar fechas por defecto si no se especifican
        if start_date is None:
            start_date = datetime.now()
        if end_date is None:
            end_date = start_date + timedelta(days=45)
            
        return TimelineBase(
            start_date=start_date,
            end_date=end_date,
            timeline_type="video_timeline",
            milestones={
                "pre_production": start_date,
                "production": None,
                "post_production": None,
                "delivery": end_date
            }
        )
    
    def create_budget(self, total_amount: float, currency: str = 'USD') -> BudgetBase:
        return BudgetBase(
            total_amount=total_amount,
            currency=currency,
            budget_type="video_budget",
            cost_breakdown={
                "pre_production": total_amount * 0.3,
                "production": total_amount * 0.4,
                "post_production": total_amount * 0.3
            }
        )

class ProjectFactoryProducer:
    @staticmethod
    def get_factory(project_type: str) -> ProjectFactory:
        factories = {
            "design": DesignProjectFactory(),
            "development": DevelopmentProjectFactory(),
            "video": VideoProjectFactory()
        }
        
        factory = factories.get(project_type.lower())
        if not factory:
            raise ValueError(f"Tipo de proyecto no soportado: {project_type}")
        return factory