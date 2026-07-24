from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.adapters.input.chat_controller import router as chat_controller
from app.config import settings

app = FastAPI(title=settings.APP_NAME)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
app.include_router(chat_controller, prefix="", tags=["agent"])
