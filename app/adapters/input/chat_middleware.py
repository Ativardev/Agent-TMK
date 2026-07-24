from fastapi import Request, HTTPException
from app.domain.entities.payload import Payload


class WhatsappMiddleware:

    @staticmethod
    async def parse_incoming_message(request: Request):
        try:
            payload: Payload = await request.json()
            content = payload.get("content", None)
            user = payload.get("user", None)
            if content is None or not isinstance(content, str) or not content.strip():
                raise HTTPException(
                    status_code=400, detail="The message cannot be empty."
                )
            if user is None or not isinstance(user, str) or not user.strip():
                raise HTTPException(status_code=400, detail="The user cannot be empty.")
            return {"content": content, "user": user}
        except Exception as e:
            raise HTTPException(status_code=400, detail=str(e))
