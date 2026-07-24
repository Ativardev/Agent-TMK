# app/tools/classify_tool.py
from typing import Dict, List
from langchain.tools import tool
from pydantic import BaseModel, Field
from app.adapters.output.api.get_class import GetClassAdapter
from app.infrastructure.langchain.semantic_searcher import SemanticSearcher
from app.domain.entities.class_ import Class_


class ClassifyInput(BaseModel):
    text: str = Field(description="Texto a clasificar")
    threshold: float = Field(default=0.40, description="Umbral similitud (0-1)")


class NizaCategoriesTool:
    """Orquesta adapter + searcher para la tool"""

    def __init__(self):
        self.adapter = GetClassAdapter()
        self.searcher = SemanticSearcher()
        self._initialized = False

    async def initialize(self) -> bool:
        """Inicializa TODO (UNA SOLA VEZ)"""
        if self._initialized:
            return True

        # 1. Carga catálogo
        catalogo = await self.adapter.get_class(1)
        if not catalogo:
            return False

        # 2. Construye embeddings
        self.searcher.build(catalogo)
        self._initialized = True
        return True

    async def classify(self, text: str, threshold: float = 0.40) -> Dict:
        """Clasifica texto → TODAS las clases similares"""
        if not await self.initialize():
            return {"success": False, "error": "No se pudo inicializar catálogo"}

        # Busca similares
        matches = self.searcher.search(text, threshold=threshold)

        # Mapea índices → objetos completos
        catalogo = self.adapter.get_cache()
        results = []
        for match in matches:
            index = match["index"]
            class_item = catalogo[index]
            results.append(
                {
                    **class_item,  # Class_ completo
                    "similarity_score": match["similarity"],
                    "confidence": match["confidence"],
                    "distance": match["distance"],
                }
            )

        return {
            "success": True,
            "classes": results,
            "count": len(results),
            "total_classes": len(catalogo),
            "threshold_used": threshold,
        }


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
    service = NizaCategoriesTool()
    result = await service.classify(text, threshold)

    if not result["success"]:
        return f"❌ Error: {result.get('error', 'Desconocido')}"

    if not result["classes"]:
        return f"❌ No se encontraron clases similares (threshold={threshold}). Prueba con threshold más bajo."

    # JSON limpio para LLM
    import json

    return json.dumps(result, default=str, indent=2)
