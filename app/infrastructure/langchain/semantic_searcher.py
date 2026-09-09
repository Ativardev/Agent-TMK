# app/infrastructure/semantic_searcher.py
from typing import List, Dict
from langchain_openai import OpenAIEmbeddings
from langchain_community.vectorstores import Chroma
from langchain_core.documents import Document
from app.domain.entities.class_ import Class_
from app.config import settings


class SemanticSearcher:
    """Solo embeddings y búsquedas vectoriales"""

    def __init__(self):
        self.embeddings = OpenAIEmbeddings(
            model=settings.OPENAI_EMBEDDINGS_MODEL, api_key=settings.OPENAI_API_KEY
        )
        self.vectorstore = None

    def build(self, catalogo: List[Class_]) -> None:
        """Construye ChromaDB desde catálogo"""
        if not catalogo:
            raise ValueError("Catálogo vacío")

        documents = [
            Document(page_content=item["descripcion"], metadata={**item, "index": i})
            for i, item in enumerate(catalogo)
        ]

        self.vectorstore = Chroma.from_documents(
            documents,
            self.embeddings,
            persist_directory="./chroma_classes_db",
            collection_metadata={"hnsw:space": "cosine"},
        )
        self.vectorstore.persist()
        print(f"✅ Vectorstore: {len(catalogo)} clases indexadas")

    def search(
        self, query: str, threshold: float = 0.3, k_max: int = 100
    ) -> List[Dict]:
        """
        Retorna TODOS los que pasen threshold (sin límite máximo)

        Args:
            threshold: distancia máxima (0.3 = ~70% similitud)
            k_max: máximo candidatos a analizar (evita 10k+)
        """
        if not self.vectorstore:
            raise ValueError("Vectorstore no inicializado")

        # Analiza TOP k_max, filtra por threshold
        candidatos = self.vectorstore.similarity_search_with_score(query, k=k_max)

        matches = []
        for doc, distance in candidatos:
            similarity = 1 - distance
            if distance < threshold:
                matches.append(
                    {
                        "distance": round(distance, 4),
                        "similarity": round(similarity, 4),
                        "confidence": round(similarity * 100, 1),
                        "index": doc.metadata["index"],
                    }
                )

        matches.sort(key=lambda x: x["similarity"], reverse=True)
        print(f"✅ {len(matches)} coincidencias (threshold={threshold})")

        # DEBUG TEMPORAL: distancias crudas de los 5 mejores candidatos,
        # sin filtrar por threshold, para calibrar el umbral real.
        todos = sorted(candidatos, key=lambda c: c[1])[:5]
        for doc, distance in todos:
            print(f"[debug-niza] clase={doc.metadata.get('clase')} distance={round(distance, 4)}")

        return matches
