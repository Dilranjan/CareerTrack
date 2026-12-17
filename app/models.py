from datetime import datetime
from sqlalchemy import String,Integer,DateTime,Text
from sqlalchemy.orm import Mapped,mapped_column
from .database import Base
class Application(Base):
    __tablename__="applications"
    id:Mapped[int]=mapped_column(Integer,primary_key=True,index=True)
    company:Mapped[str]=mapped_column(String(120),nullable=False)
    role:Mapped[str]=mapped_column(String(120),nullable=False)
    location:Mapped[str]=mapped_column(String(120),default="Remote")
    job_type:Mapped[str]=mapped_column(String(40),default="Internship")
    status:Mapped[str]=mapped_column(String(40),default="Applied")
    applied_on:Mapped[str]=mapped_column(String(20),default=lambda:datetime.now().date().isoformat())
    link:Mapped[str]=mapped_column(String(500),default="")
    notes:Mapped[str]=mapped_column(Text,default="")
    created_at:Mapped[datetime]=mapped_column(DateTime,default=datetime.utcnow)
