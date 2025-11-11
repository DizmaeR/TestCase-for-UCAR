from enum import Enum


class ReporterRole(Enum):
    OPERATOR = 'operator'
    MONITORING = 'monitoring'
    PARTNER = 'partner'

class IncidentStatus(Enum):
    PENDING = "PENDING"
    CONFIRMED = "CONFIRMED"
    COMPLETED = "COMPLETED"
    CANCELED = "CANCELED"