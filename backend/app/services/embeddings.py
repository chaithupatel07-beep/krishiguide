import hashlib
import re
from typing import List, Optional, Any
import numpy as np
from app.core.config import settings
from app.core.logging import logger

_model_instance: Optional[Any] = None
MODEL_NAME = "all-MiniLM-L6-v2"
EMBEDDING_DIM = 384


def _lightweight_embed(text: str) -> List[float]:
    """
    Zero-PyTorch 384-dimensional normalized feature-hashing embedding
    combining word unigrams, bigrams, and 3-char subword trigrams.
    Used when LOW_MEMORY_MODE=true (e.g. Render 512 MiB Free Tier) or when
    sentence-transformers is not installed.
    """
    vec = np.zeros(EMBEDDING_DIM, dtype=np.float32)
    clean = (text or "").strip().lower()
    if not clean:
        return vec.tolist()

    tokens = re.findall(r"[a-z0-9]+|[\u0900-\u097F\u0C00-\u0C7F]+", clean)
    features: List[str] = []
    for i, tok in enumerate(tokens):
        features.append(f"w:{tok}")
        if i + 1 < len(tokens):
            features.append(f"b:{tok}_{tokens[i + 1]}")
        if len(tok) >= 3:
            for j in range(len(tok) - 2):
                features.append(f"c:{tok[j:j + 3]}")

    for feat in features:
        digest = hashlib.blake2b(feat.encode("utf-8"), digest_size=8).digest()
        idx = int.from_bytes(digest[:4], "little") % EMBEDDING_DIM
        sign = 1.0 if (digest[4] & 1) == 0 else -1.0
        weight = 2.0 if feat.startswith("w:") else 1.2 if feat.startswith("b:") else 0.7
        vec[idx] += sign * weight

    norm = float(np.linalg.norm(vec))
    if norm > 0.0:
        vec /= norm
    return vec.tolist()


def get_embedding_model():
    """Lazy loader for SentenceTransformer model (skipped in LOW_MEMORY_MODE)."""
    global _model_instance
    if getattr(settings, "LOW_MEMORY_MODE", False):
        return None
    if _model_instance is None:
        try:
            from sentence_transformers import SentenceTransformer
        except ImportError:
            logger.info("sentence-transformers not installed; using lightweight 384-d embeddings.")
            return None

        logger.info(f"Loading SentenceTransformer model: {MODEL_NAME}...")
        try:
            import torch
            torch.set_num_threads(1)
            if hasattr(torch, "set_num_interop_threads"):
                torch.set_num_interop_threads(1)
        except Exception:
            pass
        try:
            _model_instance = SentenceTransformer(MODEL_NAME, local_files_only=True)
        except Exception:
            _model_instance = SentenceTransformer(MODEL_NAME)
        logger.info("SentenceTransformer model loaded successfully.")
    return _model_instance


class EmbeddingService:
    @staticmethod
    def embed_text(text: str) -> List[float]:
        """Generates a 384-dimensional normalized embedding for a single string."""
        if not text:
            return [0.0] * EMBEDDING_DIM
        model = get_embedding_model()
        if model is None:
            return _lightweight_embed(text)
        vec = model.encode(text, normalize_embeddings=True)
        return vec.tolist() if hasattr(vec, "tolist") else list(vec)

    @staticmethod
    def embed_batch(texts: List[str]) -> List[List[float]]:
        """Generates normalized embeddings for a batch of strings."""
        if not texts:
            return []
        model = get_embedding_model()
        if model is None:
            return [_lightweight_embed(t) for t in texts]
        vecs = model.encode(texts, normalize_embeddings=True, batch_size=32)
        return vecs.tolist() if hasattr(vecs, "tolist") else [list(v) for v in vecs]
