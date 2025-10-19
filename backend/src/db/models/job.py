from typing import Optional
from db.models.base import Base
from sqlalchemy import ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship

class Job(Base):
    __tablename__ = "job"

    id: Mapped[int] = mapped_column(primary_key=True)
    workflow_id: Mapped[int] = mapped_column(ForeignKey("workflow.id"))
    workflow: Mapped["Workflow"] = relationship(back_populates="jobs")
    job_status: Mapped[int]
    download_uri: Mapped[str]
    search_term: Mapped[str]
    status_message: Mapped[Optional[str]]