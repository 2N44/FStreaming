from functools import lru_cache
from fastapi import APIRouter, Depends
from services.workflow.workflow_service import WorkflowService, get_workflow_service
from services.authentication import CurrentUser
from schemas.workflow import Workflow

router = APIRouter(
    prefix = "/workflow",
    tags = ["workflow"]
)

@router.post("")
async def create_workflow(
    uri: str,
    current_user: CurrentUser,
    workflow_service: WorkflowService = Depends(get_workflow_service),
):
    workflow = await workflow_service.create_workflow(uri, current_user)
    return Workflow.model_validate(workflow)