from fastapi import APIRouter, Request, HTTPException
from fastapi.responses import JSONResponse
from app.adapters.input.chat_middleware import WhatsappMiddleware
from app.applications.use_cases.process_content import process_content
from app.adapters.input.chat_jobs import create_job, get_job

router = APIRouter()


@router.post("/chat")
async def chat_post(request: Request):
    try:
        payload = await WhatsappMiddleware.parse_incoming_message(request)
        response = await process_content(payload)
        return JSONResponse(
            status_code=200,
            content={
                "status": "success",
                "message": "Processed correctly",
                "data": response,
            },
        )
    except HTTPException as he:
        return JSONResponse(
            status_code=he.status_code,
            content={"status": "error", "message": he.detail},
        )

    except Exception:
        return JSONResponse(
            status_code=500,
            content={"status": "error", "message": "Ocurrió un error interno"},
        )


@router.post("/chat/jobs")
async def chat_job_create(request: Request):
    try:
        payload = await WhatsappMiddleware.parse_incoming_message(request)
    except HTTPException as he:
        return JSONResponse(
            status_code=he.status_code,
            content={"status": "error", "message": he.detail},
        )
    job_id = create_job(payload)
    return JSONResponse(
        status_code=202,
        content={"status": "pending", "job_id": job_id},
    )


@router.get("/chat/jobs/{job_id}")
async def chat_job_status(job_id: str):
    job = get_job(job_id)
    if job is None:
        return JSONResponse(
            status_code=404,
            content={"status": "error", "message": "Job not found"},
        )
    content = {"status": job["status"], "job_id": job_id}
    if job["status"] == "done":
        content["data"] = job["data"]
    return JSONResponse(status_code=200, content=content)


@router.get("/chat")
async def chat_get():
    return JSONResponse(
        status_code=200,
        content={"status": "success", "message": "Processed correctly"},
    )


@router.get("/")
async def chat_get():
    return JSONResponse(
        status_code=200,
        content={"status": "success", "message": "Processed correctly"},
    )
