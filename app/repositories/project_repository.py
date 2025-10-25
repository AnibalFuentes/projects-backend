from sqlalchemy.orm import Session
from typing import List, Optional
from datetime import datetime
import json
from app.models.database_models import ProjectDB, TaskDB, ResourceDB, TimelineDB, BudgetDB
from app.models.pydantic_models import ProjectCreate, ProjectResponse

class ProjectRepository:
    def __init__(self, db: Session):
        self.db = db
    
    def _serialize_milestones(self, milestones: dict) -> dict:
        """Convierte objetos datetime en strings para serialización JSON"""
        if not milestones:
            return milestones
        
        serialized = {}
        for key, value in milestones.items():
            if isinstance(value, datetime):
                serialized[key] = value.isoformat()
            elif isinstance(value, dict):
                serialized[key] = self._serialize_milestones(value)
            else:
                serialized[key] = value
        return serialized
    
    def _serialize_cost_breakdown(self, cost_breakdown: dict) -> dict:
        """Serializa el desglose de costos para JSON"""
        if not cost_breakdown:
            return cost_breakdown
        
        # Para cost_breakdown, solo nos aseguramos de que sean tipos básicos
        serialized = {}
        for key, value in cost_breakdown.items():
            if isinstance(value, (int, float, str, bool)) or value is None:
                serialized[key] = value
            else:
                # Convertir otros tipos a string
                serialized[key] = str(value)
        return serialized
    
    def create_project(self, project_data: ProjectCreate) -> ProjectDB:
        # Crear proyecto principal
        db_project = ProjectDB(
            name=project_data.name,
            description=project_data.description,
            project_type=project_data.project_type
        )
        self.db.add(db_project)
        self.db.flush()  # Para obtener el ID
        
        # Crear tareas
        for task in project_data.tasks:
            db_task = TaskDB(
                title=task.title,
                description=task.description,
                task_type=task.task_type,
                estimated_hours=task.estimated_hours,
                project_id=db_project.id
            )
            self.db.add(db_task)
        
        # Crear recursos
        db_resources = []
        for resource in project_data.resources:
            db_resource = ResourceDB(
                name=resource.name,
                resource_type=resource.resource_type,
                hourly_rate=resource.hourly_rate,
                description=resource.description
            )
            self.db.add(db_resource)
            db_resources.append(db_resource)
        
        self.db.flush()
        
        # Asociar recursos al proyecto
        db_project.resources = db_resources
        
        # Crear timeline - SERIALIZAR milestones
        serialized_milestones = self._serialize_milestones(project_data.timeline.milestones)
        
        db_timeline = TimelineDB(
            start_date=project_data.timeline.start_date,
            end_date=project_data.timeline.end_date,
            timeline_type=project_data.timeline.timeline_type,
            milestones=serialized_milestones,
            project_id=db_project.id
        )
        self.db.add(db_timeline)
        
        # Crear budget - SERIALIZAR cost_breakdown
        serialized_cost_breakdown = self._serialize_cost_breakdown(project_data.budget.cost_breakdown)
        
        allocated = sum(resource.hourly_rate * 40 for resource in db_resources)  # Estimación simple
        db_budget = BudgetDB(
            total_amount=project_data.budget.total_amount,
            allocated_amount=allocated,
            currency=project_data.budget.currency,
            budget_type=project_data.budget.budget_type,
            cost_breakdown=serialized_cost_breakdown,
            project_id=db_project.id
        )
        self.db.add(db_budget)
        
        self.db.commit()
        self.db.refresh(db_project)
        return db_project
    
    def get_project(self, project_id: int) -> Optional[ProjectDB]:
        return self.db.query(ProjectDB).filter(ProjectDB.id == project_id).first()
    
    def get_all_projects(self) -> List[ProjectDB]:
        return self.db.query(ProjectDB).all()
    
    def delete_project(self, project_id: int) -> bool:
        project = self.get_project(project_id)
        if project:
            self.db.delete(project)
            self.db.commit()
            return True
        return False
    
    def clone_project(self, original_project: ProjectDB, new_name: str) -> ProjectDB:
        """Clona un proyecto existente en la base de datos"""
        # Crear nuevo proyecto copiando los datos
        cloned_project = ProjectDB(
            name=new_name,
            description=original_project.description,
            project_type=original_project.project_type,
            status='active'
        )
        self.db.add(cloned_project)
        self.db.flush()
        
        # Clonar tareas
        for task in original_project.tasks:
            cloned_task = TaskDB(
                title=task.title,
                description=task.description,
                task_type=task.task_type,
                estimated_hours=task.estimated_hours,
                is_completed=False,  # Resetear estado
                project_id=cloned_project.id
            )
            self.db.add(cloned_task)
        
        # Clonar recursos (nuevas instancias)
        cloned_resources = []
        for resource in original_project.resources:
            cloned_resource = ResourceDB(
                name=resource.name,
                resource_type=resource.resource_type,
                hourly_rate=resource.hourly_rate,
                description=resource.description
            )
            self.db.add(cloned_resource)
            cloned_resources.append(cloned_resource)
        
        self.db.flush()
        cloned_project.resources = cloned_resources
        
        # Clonar timeline - Asegurar serialización
        if original_project.timeline:
            serialized_milestones = self._serialize_milestones(original_project.timeline.milestones)
            
            cloned_timeline = TimelineDB(
                start_date=original_project.timeline.start_date,
                end_date=original_project.timeline.end_date,
                timeline_type=original_project.timeline.timeline_type,
                milestones=serialized_milestones,
                project_id=cloned_project.id
            )
            self.db.add(cloned_timeline)
        
        # Clonar budget - Asegurar serialización
        if original_project.budget:
            serialized_cost_breakdown = self._serialize_cost_breakdown(original_project.budget.cost_breakdown)
            
            cloned_budget = BudgetDB(
                total_amount=original_project.budget.total_amount,
                allocated_amount=0.0,  # Resetear
                currency=original_project.budget.currency,
                budget_type=original_project.budget.budget_type,
                cost_breakdown=serialized_cost_breakdown,
                project_id=cloned_project.id
            )
            self.db.add(cloned_budget)
        
        self.db.commit()
        self.db.refresh(cloned_project)
        return cloned_project