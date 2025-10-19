from pydantic import BaseModel, ConfigDict
from typing import Optional, List
from schemas.job import Job

class Workflow(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    workflow_status: int
    uri: str
    status_message: Optional[str]
    jobs: List[Job]