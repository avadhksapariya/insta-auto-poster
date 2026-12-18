from fastapi import APIRouter

from app.shared.schemas import APIResponse
from app.shared.responses import success
from app.modules.pipeline.schemas import GenerateRequest, PipelineResult
from app.modules.pipeline.service import execute_pipeline

router = APIRouter(prefix="/pipeline", tags=["Pipeline"])


@router.post("/run", response_model=APIResponse[PipelineResult])
def run_pipeline(req: GenerateRequest):
    message, result = execute_pipeline(req)
    return success(message=message, data=result)
