from typing import List, Optional
from db.models.base import Base
from sqlalchemy.orm import Mapped, mapped_column, relationship

class Workflow(Base):
    __tablename__ = "workflow"

    id: Mapped[int] = mapped_column(primary_key=True)
    workflow_status: Mapped[int]
    uri: Mapped[str]
    status_message: Mapped[Optional[str]]
    user_id: Mapped[int]
    jobs: Mapped[List["Job"]] = relationship(back_populates="workflow")