# """OpenAI query embedding for live retrieval."""

# from __future__ import annotations

# from openai import OpenAI

# from app.config import settings


# # Create the OpenAI client once and reuse it.
# def _client() -> OpenAI:
#     return OpenAI(api_key=settings.openai_api_key)


# def embed_query(text: str) -> list[float]:
#     response = _client().embeddings.create(
#         input=[text],
#         model=settings.openai_embedding_model,
#         dimensions=settings.openai_embedding_dimensions,
#     )
#     embedding = response.data[0].embedding
#     expected_dims = settings.openai_embedding_dimensions
#     if len(embedding) != expected_dims:
#         raise ValueError(
#             f"Expected embedding dimension {expected_dims}, got {len(embedding)}"
#         )
#     return embedding


"""OpenAI query embedding for live retrieval."""

from __future__ import annotations

from functools import lru_cache

import openai.resources  # noqa: F401
from openai import OpenAI

from app.config import settings


@lru_cache(maxsize=1)
def _client() -> OpenAI:
    return OpenAI(api_key=settings.openai_api_key)


def embed_query(text: str) -> list[float]:
    response = _client().embeddings.create(
        input=[text],
        model=settings.openai_embedding_model,
        dimensions=settings.openai_embedding_dimensions,
    )
    embedding = response.data[0].embedding
    expected_dims = settings.openai_embedding_dimensions
    if len(embedding) != expected_dims:
        raise ValueError(
            f"Expected embedding dimension {expected_dims}, got {len(embedding)}"
        )
    return embedding