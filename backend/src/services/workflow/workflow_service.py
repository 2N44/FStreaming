from functools import lru_cache
from fastapi import Depends, HTTPException
from services.workflow.extractor import Extractor
from services.workflow.filtering import Filter
from common.enumerations.job_status import JobStatus
from common.enumerations.workflow_status import WorkflowStatus
from db.models.job import Job
from db.models.workflow import Workflow
from sqlalchemy.orm import Session
from db.core import get_db
from schemas.token import TokenData

@lru_cache
def get_extractor() -> Extractor:
    return Extractor()

def get_filter() -> Filter:
    return Filter()

class WorkflowService():

    def __init__(
        self,
        extractor: Extractor,
        response_filter: Filter,
        db_session: Session
    ):
        self.extractor = extractor
        self.response_filter = response_filter
        self.session = db_session

    async def create_workflow(self, uri: str, current_user: TokenData) -> Workflow:
        try:
            responses = await self.extractor.extract_info_from_url(uri)
        except Exception as e:
            raise HTTPException(status_code=500, detail=f"URL extraction failed: {str(e)}")

        responses = self.response_filter.filter_responses(responses)
        jobs = []
        for response in responses:
            job = Job(
                job_status = JobStatus.Created.value,
                download_uri = response["format"]["url"],
                search_term = response["search_term"],
            )
            jobs.append(job)

        workflow = Workflow(
            workflow_status = WorkflowStatus.Created.value,
            uri = uri,
            jobs = jobs,
            user_id = current_user.user_id
        )

        self.session.add(workflow)
        self.session.commit()
        self.session.refresh(workflow)

        return workflow
        
def get_workflow_service(
    extractor: Extractor = Depends(get_extractor),
    response_filter: Filter = Depends(get_filter),
    db_session: Session = Depends(get_db),
) -> WorkflowService:
    return WorkflowService(extractor, response_filter, db_session)