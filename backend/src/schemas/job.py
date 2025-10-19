from pydantic import BaseModel, ConfigDict
from typing import Optional

class Job(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    job_status: int
    download_uri: str
    search_term: str
    status_message: Optional[str]