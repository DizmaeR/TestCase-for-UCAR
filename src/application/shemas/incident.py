from datetime import datetime

from pydantic import BaseModel

from src.application.enums import ReporterRole, IncidentStatus


class IncidentResponseDTO(BaseModel):
    id: int
    description: str
    reporter: ReporterRole
    status: IncidentStatus
    created_at: datetime
    updated_at: datetime

class IncidentCreateDTO(BaseModel):
    description: str
    reporter: ReporterRole
