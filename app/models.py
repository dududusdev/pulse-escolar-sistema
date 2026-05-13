from datetime import datetime
from sqlalchemy import Column, Integer, String, DateTime
from app.database import Base

class DelayRecord(Base):
    __tablename__ = 'delay_records'
    id = Column(Integer, primary_key=True)
    student_name = Column(String(120), nullable=False)
    class_name = Column(String(50), nullable=False)
    reason = Column(String(255), nullable=False)
    status = Column(String(30), default='pendente')
    created_at = Column(DateTime, default=datetime.utcnow)
