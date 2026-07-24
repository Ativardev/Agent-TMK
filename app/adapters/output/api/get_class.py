import httpx
from typing import List, Optional
from app.domain.entities.class_ import Class_
from app.config import settings
from app.constants.endpoints import GET_CLASS


class GetClassAdapter:
    _cache: List[Class_] = []

    def __init__(self):
        self.base_url = settings.API_BASE_URL

    async def get_class(self, class_id: int) -> Optional[Class_]:
        """
        Devuelve la categoría desde la cache si existe,
        si no, consulta el endpoint de forma asíncrona.
        """
        # Search in cache
        cached = next((c for c in self._cache if c._id == class_id), None)
        if cached:
            return cached

        # If not in cache, get from endpoint
        try:
            url = f"{self.base_url}{GET_CLASS}"
            async with httpx.AsyncClient(timeout=10) as client:
                response = await client.get(url)
                response.raise_for_status()
                data = response.json()

            # Map dicts to Class_ objects
            self._cache = [Class_(**item) for item in data]

            # Return the one that matches
            return next((c for c in self._cache if c._id == class_id), None)

        except httpx.RequestError as e:
            print("Error in the request:", e)
            return None
        except httpx.HTTPStatusError as e:
            print("Error in the server response:", e)
            return None
        except Exception as e:
            print("Unexpected error:", e)
            return None
