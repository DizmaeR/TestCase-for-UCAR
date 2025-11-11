from fastapi import Depends
from sqlalchemy.ext.asyncio import AsyncSession

from src.infrastructure.postgres.connection import get_db_session
from src.infrastructure.postgres.gateways.incident import IncidentDBGateway
from src.services.incident.service import IncidentService


def get_incident_service(
    db_session: AsyncSession = Depends(get_db_session)
) -> IncidentService:
    gateway = IncidentDBGateway(session=db_session)
    return IncidentService(incident_gateway=gateway)