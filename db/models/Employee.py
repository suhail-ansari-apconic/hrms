from db.base import Base
from sqlalchemy import String
from sqlalchemy.orm import Mapped
from sqlalchemy.orm import mapped_column
from typing import Optional
from sqlalchemy import ForeignKey
from sqlalchemy.orm import relationship

class Employee(Base):
  __tablename__ = "employees"

  id:Mapped[str] = mapped_column(String(36), primary_key=True, index=True)
  name:Mapped[str] = mapped_column(String(128), index=True)
  email:Mapped[str] = mapped_column(String(128), unique=True, index=True)
  position:Mapped[str] = mapped_column(String(128))
  manager_id:Mapped[Optional[str]] = mapped_column(ForeignKey("employees.id"), nullable=True)
  manager:Mapped[Optional["Employee"]] = relationship(remote_side="Employee.id", back_populates="subordinates")
  subordinates:Mapped[list["Employee"]] = relationship(back_populates="manager", foreign_keys="Employee.manager_id")
  
  def __repr__(self):
    return super().__repr__() + f"(id={self.id}, name={self.name}, email={self.email}, position={self.position}, manager_id={self.manager_id})"