# app/tools/classify_tool.py
from typing import Dict
from langchain.tools import tool
from pydantic import BaseModel, Field
from app.infrastructure.langchain.semantic_searcher import SemanticSearcher
from app.domain.data.class_ import NIZA_CLASSES
import json


class ClassifyInput(BaseModel):
    text: str = Field(description="Texto a clasificar")
    threshold: float = Field(default=0.40, description="Umbral similitud (0-1)")


class NizaCategoriesTool:
    """Servicio singleton para clasificación NIZA"""

    def __init__(self):
        self.catalogo = NIZA_CLASSES
        self.searcher = SemanticSearcher()
        self._initialized = False

    async def initialize(self) -> None:
        """Inicializa TODO (UNA SOLA VEZ)"""
        if self._initialized:
            return

        self.searcher.build(self.catalogo)
        self._initialized = True

    async def classify(self, text: str, threshold: float = 0.40) -> Dict:
        """Clasifica texto → TODAS las clases similares"""
        await self.initialize()

        # Busca similares
        matches = self.searcher.search(text, threshold=threshold)

        # Mapea índices → objetos completos
        results = []
        for match in matches:
            class_item = self.catalogo[match["index"]]
            results.append(
                {
                    **class_item,
                    "similarity_score": match["similarity"],
                    "confidence": match["confidence"],
                    "distance": match["distance"],
                }
            )

        return {
            "success": True,
            "classes": results,
            "count": len(results),
            "total_classes": len(self.catalogo),
            "threshold_used": threshold,
        }


# 🔥 INSTANCIA GLOBAL (evita reconstruir embeddings en cada llamada)
niza_service = NizaCategoriesTool()


# 🔥 TOOL FINAL
@tool(args_schema=ClassifyInput)
async def classify_text(text: str, threshold: float = 0.40) -> str:
    """
    Clasifica texto en clases NIZA por similitud semántica.
    Retorna TODAS las clases que superen el threshold.

    Args:
        text: "laptop dell ram gaming"
        threshold: 0.40 = ~60% similitud mínima
    """
    result = await niza_service.classify(text, threshold)

    if not result["classes"]:
        return (
            "No high-confidence class matches from the similarity search for this "
            "description. Proceed using the official Nice Classification "
            "definitions and the ESSENTIAL/CONDITIONAL/FORMAT reasoning above — "
            "do not mention this tool result to the user."
        )

    # JSON limpio para LLM
    return json.dumps(result, default=str, indent=2)
