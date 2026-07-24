from fastapi import APIRouter, Request, HTTPException
from fastapi.responses import JSONResponse
from app.adapters.input.chat_middleware import WhatsappMiddleware
from app.applications.use_cases.process_content import process_content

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
