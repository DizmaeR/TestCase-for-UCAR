from typing import List, Optional

from fastapi import Depends, APIRouter

from src.application.enums import IncidentStatus
from src.application.errors.incident import IncidentNotFoundException
from src.application.shemas.incident import IncidentResponseDTO, IncidentCreateDTO
from src.presentation.fastapi.dependencies import get_incident_service
from src.services.incident.service import IncidentService

ROUTER = APIRouter(prefix="/incident", tags=["incident"])

@ROUTER.post("/", response_model=IncidentResponseDTO, summary="Создать сообщение об ошибке")
async def create_incident(
    incident_data: IncidentCreateDTO,
    incident_service: IncidentService = Depends(get_incident_service)
) -> IncidentResponseDTO:
    return await incident_service.create_incident(incident_data)

@ROUTER.get("/all", response_model=List[IncidentResponseDTO], summary="Получить список инцидентов")
async def get_all_incidents(
        filter_status: Optional[IncidentStatus] = None,
        incident_service: IncidentService = Depends(get_incident_service)
)-> List[IncidentResponseDTO]:
    return await incident_service.get_all_incidents(filter_status)

@ROUTER.post("/change_status", responses={404: {"description": str(IncidentNotFoundException())}}, response_model=IncidentResponseDTO, summary="Изменить статус заявки")
async def change_status_incident(
        incident_id: int,
        new_status: IncidentStatus,
        incident_service: IncidentService = Depends(get_incident_service),
)-> IncidentResponseDTO:
    return await incident_service.change_status_incident(incident_id, new_status)