from pydantic import BaseModel
from typing import List, Optional, Dict, Any
from datetime import datetime

# Schemas base
class TaskBase(BaseModel):
    title: str
    description: str
    task_type: str
    estimated_hours: float = 0.0

class ResourceBase(BaseModel):
    name: str
    resource_type: str
    hourly_rate: float
    description: Optional[str] = None

class TimelineBase(BaseModel):
    start_date: datetime
    end_date: Optional[datetime] = None
    timeline_type: str
    milestones: Optional[Dict[str, Any]] = None

class BudgetBase(BaseModel):
    total_amount: float
    currency: str = 'USD'
    budget_type: str
    cost_breakdown: Optional[Dict[str, Any]] = None

# Schemas para requests
class ProjectCreate(BaseModel):
    name: str
    description: str
    project_type: str  # 'design', 'development', 'video'
    tasks: List[TaskBase]
    resources: List[ResourceBase]
    timeline: TimelineBase
    budget: BudgetBase

class ProjectClone(BaseModel):
    name: str
    modifications: Optional[Dict[str, Any]] = None

# Schemas para responses
class TaskResponse(TaskBase):
    id: int
    is_completed: bool

    class Config:
        from_attributes = True

class ResourceResponse(ResourceBase):
    id: int

    class Config:
        from_attributes = True

class TimelineResponse(TimelineBase):
    id: int

    class Config:
        from_attributes = True

class BudgetResponse(BudgetBase):
    id: int
    allocated_amount: float

    class Config:
        from_attributes = True

class ProjectResponse(BaseModel):
    id: int
    name: str
    description: str
    project_type: str
    status: str
    created_at: datetime
    tasks: List[TaskResponse]
    resources: List[ResourceResponse]
    timeline: TimelineResponse
    budget: BudgetResponse

    class Config:
        from_attributes = True