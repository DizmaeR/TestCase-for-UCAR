from typing import List, Optional
from uuid import UUID

from src.application.enums import IncidentStatus
from src.application.shemas.incident import IncidentCreateDTO, IncidentResponseDTO
from src.infrastructure.postgres.gateways.incident import IncidentDBGateway


class IncidentService:
    def __init__(self, incident_gateway: IncidentDBGateway):
        self.incident_gateway = incident_gateway

    async def create_incident(self, incident: IncidentCreateDTO)-> IncidentResponseDTO:
        return await self.incident_gateway.create_incident(incident)

    async def get_all_incidents(self, filter_status: Optional[IncidentStatus] = None)-> List[IncidentResponseDTO]:
        return await self.incident_gateway.get_all_incidents(filter_status)

    async def change_status_incident(self, incident_id: int, new_status: IncidentStatus) -> IncidentResponseDTO:
        return await self.incident_gateway.change_status_incident(incident_id, new_status)