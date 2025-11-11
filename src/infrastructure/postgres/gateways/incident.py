from datetime import datetime
from typing import List, Optional
from uuid import UUID

from authlib import author
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from src.application.enums import IncidentStatus
from src.application.errors.incident import IncidentNotFoundException
from src.application.shemas.incident import IncidentResponseDTO, IncidentCreateDTO
from src.infrastructure.postgres.models.incident import Incident


class IncidentDBGateway:
    def __init__(
        self,
        session: AsyncSession
    ):
        self.session = session

    async def get_current_incident(self, incident_id: UUID) -> IncidentResponseDTO:
        result = await self.session.execute(select(Incident).where(Incident.id == incident_id))
        incident: Incident = result.scalars().first()
        if incident is None:
            raise IncidentNotFoundException()
        return IncidentResponseDTO(**incident.as_dict())


    async def create_incident(
            self,
            incident_data: IncidentCreateDTO,
    ) -> IncidentResponseDTO:
        new_incident = Incident(
            description=incident_data.description,
            reporter=incident_data.reporter.value,
            status= IncidentStatus.PENDING.value,
        )
        self.session.add(new_incident)
        await self.session.commit()
        await self.session.refresh(new_incident)
        return await self.get_current_incident(new_incident.id)

    async def get_all_incidents(self, filter_status: Optional[IncidentStatus] = None)-> List[IncidentResponseDTO]: #Можно расписать два случая при None и нет
        if filter_status is not None:
            result = await self.session.execute(
                select(Incident).where(
                    Incident.status == filter_status.value
                )
            )
        else:
            result = await self.session.execute(
                select(Incident)
            )
        incidents = result.scalars().all()
        return [IncidentResponseDTO.model_validate(incident.as_dict()) for incident in incidents]

    async def change_status_incident(self, incident_id: int, new_status: IncidentStatus)-> IncidentResponseDTO:
        result = await self.session.execute(
            select(Incident).where(Incident.id == incident_id)
        )
        incident: Incident = result.scalars().first()
        if incident is None:
            raise IncidentNotFoundException()

        if new_status == IncidentStatus.PENDING:
            incident.status = IncidentStatus.PENDING.value
        elif new_status == IncidentStatus.CONFIRMED:
            incident.status = IncidentStatus.CONFIRMED.value
        elif new_status == IncidentStatus.CANCELED:
            incident.status = IncidentStatus.CANCELED.value
        await self.session.commit()
        await self.session.refresh(incident)
        return await self.get_current_incident(incident.id)
