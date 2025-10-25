from sqlalchemy import Column, Integer, String, Float, DateTime, Boolean, Text, ForeignKey, Table, JSON
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import relationship
from sqlalchemy import event
from datetime import datetime
import json

Base = declarative_base()

# JSON encoder personalizado que maneja datetime
class DateTimeEncoder(json.JSONEncoder):
    def default(self, obj):
        if isinstance(obj, datetime):
            return obj.isoformat()
        return super().default(obj)

# Tabla de relación muchos a muchos para proyectos y recursos
project_resources = Table(
    'project_resources',
    Base.metadata,
    Column('project_id', Integer, ForeignKey('projects.id')),
    Column('resource_id', Integer, ForeignKey('resources.id'))
)

class ProjectDB(Base):
    __tablename__ = "projects"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(255), nullable=False)
    description = Column(Text)
    project_type = Column(String(50), nullable=False)  # 'design', 'development', 'video'
    status = Column(String(50), default='active')
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    # Relaciones
    tasks = relationship("TaskDB", back_populates="project", cascade="all, delete-orphan")
    resources = relationship("ResourceDB", secondary=project_resources, back_populates="projects")
    timeline = relationship("TimelineDB", back_populates="project", uselist=False, cascade="all, delete-orphan")
    budget = relationship("BudgetDB", back_populates="project", uselist=False, cascade="all, delete-orphan")

class TaskDB(Base):
    __tablename__ = "tasks"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(255), nullable=False)
    description = Column(Text)
    task_type = Column(String(50), nullable=False)
    is_completed = Column(Boolean, default=False)
    estimated_hours = Column(Float, default=0.0)
    project_id = Column(Integer, ForeignKey("projects.id"))

    project = relationship("ProjectDB", back_populates="tasks")

class ResourceDB(Base):
    __tablename__ = "resources"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(255), nullable=False)
    resource_type = Column(String(50), nullable=False)
    hourly_rate = Column(Float, nullable=False)
    description = Column(Text)

    projects = relationship("ProjectDB", secondary=project_resources, back_populates="resources")

class TimelineDB(Base):
    __tablename__ = "timelines"

    id = Column(Integer, primary_key=True, index=True)
    start_date = Column(DateTime, nullable=False)
    end_date = Column(DateTime)
    timeline_type = Column(String(50), nullable=False)
    milestones = Column(JSON)  # Almacena hitos como JSON
    project_id = Column(Integer, ForeignKey("projects.id"), unique=True)

    project = relationship("ProjectDB", back_populates="timeline")

class BudgetDB(Base):
    __tablename__ = "budgets"

    id = Column(Integer, primary_key=True, index=True)
    total_amount = Column(Float, nullable=False)
    allocated_amount = Column(Float, default=0.0)
    currency = Column(String(10), default='USD')
    budget_type = Column(String(50), nullable=False)
    cost_breakdown = Column(JSON)  # Desglose de costos como JSON
    project_id = Column(Integer, ForeignKey("projects.id"), unique=True)

    project = relationship("ProjectDB", back_populates="budget")

# Evento para asegurar que los datos JSON se serialicen correctamente
@event.listens_for(TimelineDB, 'before_insert')
@event.listens_for(TimelineDB, 'before_update')
@event.listens_for(BudgetDB, 'before_insert')
@event.listens_for(BudgetDB, 'before_update')
def receive_before_insert(mapper, connection, target):
    """Convierte automáticamente objetos datetime a strings en campos JSON"""
    if hasattr(target, 'milestones') and target.milestones:
        target.milestones = json.loads(json.dumps(target.milestones, cls=DateTimeEncoder))
    
    if hasattr(target, 'cost_breakdown') and target.cost_breakdown:
        target.cost_breakdown = json.loads(json.dumps(target.cost_breakdown, cls=DateTimeEncoder))