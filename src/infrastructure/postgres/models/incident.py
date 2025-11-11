from datetime import datetime

from sqlalchemy import Column, String, DateTime, Integer
from src.infrastructure.postgres.connection import Base


class Incident(Base):
    __tablename__ = "incidents"
    id = Column(Integer, primary_key=True)
    description = Column(String, nullable=False)
    status = Column(String, nullable=False)
    reporter = Column(String, nullable=False)
    created_at = Column(DateTime, default=datetime.now, nullable=False)
    updated_at = Column(DateTime, default=datetime.now, onupdate=datetime.now, nullable=False)
