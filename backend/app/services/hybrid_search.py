import math
import re
from typing import List, Dict, Any, Optional, Set
from collections import Counter
from app.core.config import settings
from app.core.logging import logger
from app.services.intent_detection import CROP_SYNONYMS

STOP_WORDS = {
    "a", "about", "above", "after", "again", "against", "all", "am", "an", "and", "any", "are",
    "as", "at", "be", "because", "been", "before", "being", "below", "between", "both", "but",
    "by", "could", "did", "do", "does", "doing", "down", "during", "each", "few", "for", "from",
    "further", "had", "has", "have", "having", "he", "her", "here", "hers", "herself", "him",
    "himself", "his", "how", "i", "if", "in", "into", "is", "it", "its", "itself", "me", "more",
    "most", "my", "myself", "no", "nor", "not", "of", "off", "on", "once", "only", "or", "other",
    "ought", "our", "ours", "ourselves", "out", "over", "own", "same", "she", "should", "so",
    "some", "such", "than", "that", "the", "their", "theirs", "them", "themselves", "then",
    "there", "these", "they", "this", "those", "through", "to", "too", "under", "until", "up",
    "very", "was", "we", "were", "what", "when", "where", "which", "while", "who", "whom",
    "why", "with", "would", "you", "your", "yours", "yourself", "yourselves", "what", "is", "the",
    "best", "for"
}


def tokenize(text: str) -> List[str]:
    """Tokenizes text into lowercase alphanumeric and Indic script keywords excluding stop words."""
    tokens = re.findall(r"[a-zA-Z0-9_\-\.]{2,}|[\u0900-\u097F\u0C00-\u0C7F]{2,}", text.lower())
    return [t for t in tokens if t not in STOP_WORDS]


class BM25Scorer:
    """Lightweight in-memory BM25 Okapi implementation for agricultural lexical retrieval."""

    def __init__(self, corpus: List[str], k1: float = 1.5, b: float = 0.75):
        self.k1 = k1
        self.b = b
        self.corpus_size = len(corpus)
        self.doc_lens = [len(tokenize(doc)) for doc in corpus]
        self.avg_doc_len = sum(self.doc_lens) / max(self.corpus_size, 1)
        self.doc_freqs: Dict[str, int] = Counter()
        self.doc_token_counts: List[Counter] = []

        for doc in corpus:
            tokens = tokenize(doc)
            counts = Counter(tokens)
            self.doc_token_counts.append(counts)
            for token in counts.keys():
                self.doc_freqs[token] += 1

    def score(self, query: str, doc_idx: int) -> float:
        """Calculates BM25 score for a specific document given a query."""
        if doc_idx >= self.corpus_size:
            return 0.0

        query_tokens = list(dict.fromkeys(tokenize(query)))
        if not query_tokens:
            return 0.0

        doc_len = self.doc_lens[doc_idx]
        counts = self.doc_token_counts[doc_idx]
        score = 0.0

        for token in query_tokens:
            if token not in counts:
                continue

            freq = counts[token]
            df = self.doc_freqs.get(token, 0)
            # Standard Lucene/BM25 IDF formula
            idf = math.log(1.0 + (self.corpus_size - df + 0.5) / (df + 0.5))
            numerator = freq * (self.k1 + 1.0)
            denominator = freq + self.k1 * (1.0 - self.b + self.b * (doc_len / max(self.avg_doc_len, 1)))
            score += idf * (numerator / denominator)

        return score


class HybridSearchService:
    """
    Combines dense semantic vector search with lexical BM25 keyword matching
    using Reciprocal Rank Fusion (RRF) and weighted linear interpolation.
    """

    @staticmethod
    def combine_results(
        semantic_hits: List[Dict[str, Any]],
        all_candidate_chunks: List[Dict[str, Any]],
        query: str,
        semantic_weight: float = 0.65,
        lexical_weight: float = 0.35,
        top_k: int = 4,
        threshold: float = 0.20,
        category_filter: Optional[str] = None,
        crop_filter: Optional[str] = None,
        preferred_language: str = "English",
    ) -> List[Dict[str, Any]]:
        """
        Takes semantic search hits and candidate chunks, applies BM25 scoring,
        crop/topic metadata affinity & filtering, deduplication, and hybrid rank fusion.
        """
        if not semantic_hits and not all_candidate_chunks:
            return []

        # Map semantic scores by chunk unique identifier (document_id + chunk_index)
        semantic_score_map: Dict[str, float] = {}
        chunk_lookup: Dict[str, Dict[str, Any]] = {}

        for hit in semantic_hits:
            key = f"{hit.get('document_id')}_{hit.get('chunk_index')}"
            semantic_score_map[key] = float(hit.get("score") or hit.get("similarity") or 0.0)
            chunk_lookup[key] = hit

        # Build corpus for BM25
        corpus_items = []
        corpus_keys = []
        for c in all_candidate_chunks:
            key = f"{c.get('document_id')}_{c.get('chunk_index')}"
            text = c.get("chunk_text") or c.get("text", "")
            if text:
                corpus_items.append(text)
                corpus_keys.append(key)
                if key not in chunk_lookup:
                    chunk_lookup[key] = c
                else:
                    # Merge meta_info if available from DB
                    if c.get("meta_info") and not chunk_lookup[key].get("meta_info"):
                        chunk_lookup[key]["meta_info"] = c.get("meta_info")

        # Compute BM25 scores and distinct query-token match counts
        bm25_score_map: Dict[str, float] = {}
        raw_bm25_map: Dict[str, float] = {}
        matched_token_count_map: Dict[str, int] = {}
        q_unique_tokens = list(dict.fromkeys(tokenize(query)))
        if corpus_items:
            bm25 = BM25Scorer(corpus_items)
            max_bm25 = 0.0001
            raw_scores = []
            for idx in range(len(corpus_items)):
                s = bm25.score(query, idx)
                raw_scores.append(s)
                if s > max_bm25:
                    max_bm25 = s

            # Normalize BM25 scores to [0, 1] with a floor denominator so a single
            # accidental token hit on an out-of-domain query does not inflate to 1.0
            norm_denom = max(max_bm25, 5.0)
            for idx, key in enumerate(corpus_keys):
                raw_bm25_map[key] = raw_scores[idx]
                bm25_score_map[key] = min(1.0, raw_scores[idx] / norm_denom)
                tok_counts = bm25.doc_token_counts[idx]
                matched_token_count_map[key] = sum(1 for t in q_unique_tokens if t in tok_counts)

        # Merge and calculate weighted hybrid scores with crop/topic relevance
        all_keys = set(semantic_score_map.keys()).union(set(bm25_score_map.keys()))
        hybrid_results: List[Dict[str, Any]] = []
        seen_text_sigs: Set[str] = set()

        for key in all_keys:
            chunk = chunk_lookup.get(key)
            if not chunk:
                continue

            raw_text = (chunk.get("text") or chunk.get("chunk_text") or "").strip()
            if not raw_text:
                continue

            # Deduplicate identical or near-identical text passages
            text_sig = re.sub(r"\s+", " ", raw_text.lower())[:140]
            if text_sig in seen_text_sigs:
                continue

            meta = chunk.get("meta_info") or {}
            doc_name = (chunk.get("document_name") or "").lower()
            chunk_topic = (chunk.get("category") or meta.get("topic") or meta.get("category") or "").lower()
            chunk_crop = (meta.get("crop") or "").lower()
            searchable_text = f"{doc_name} {raw_text.lower()}"

            sem_score = semantic_score_map.get(key, 0.0)
            lex_score = bm25_score_map.get(key, 0.0)
            raw_lex = raw_bm25_map.get(key, 0.0)
            combined_score = (semantic_weight * sem_score) + (lexical_weight * lex_score)

            # Out-of-domain safeguard: when neither a specific topic nor crop was detected,
            # require meaningful semantic or multi-token lexical alignment so a single
            # accidental generic word (e.g. 'tree' in 'binary tree') does not leak chunks.
            if (not category_filter or category_filter == "general") and not crop_filter:
                matched_toks = matched_token_count_map.get(key, 0)
                min_sem_low = 0.12 if settings.LOW_MEMORY_MODE else 0.22
                min_sem_en = 0.16 if settings.LOW_MEMORY_MODE else 0.28
                min_lex = 3.5 if settings.LOW_MEMORY_MODE else 5.5
                if sem_score < min_sem_low and raw_lex < min_lex:
                    continue
                if preferred_language == "English" and sem_score < min_sem_en and matched_toks < 2 and raw_lex < 10.0:
                    continue

            # Topic-specific filtering & affinity boost
            if category_filter and category_filter != "general":
                cat_low = category_filter.lower()
                if chunk_topic and chunk_topic == cat_low:
                    combined_score += 0.24
                elif cat_low == "pest" and chunk_topic in ("fertilizer", "irrigation", "scheme", "economics", "modern"):
                    combined_score -= 0.30
                elif cat_low == "fertilizer" and chunk_topic in ("pest", "scheme", "economics"):
                    combined_score -= 0.30
                elif cat_low == "irrigation" and chunk_topic in ("pest", "scheme", "fertilizer"):
                    combined_score -= 0.28
                elif cat_low == "soil" and chunk_topic in ("pest", "scheme", "irrigation"):
                    combined_score -= 0.25
                elif cat_low == "scheme" and chunk_topic != "scheme":
                    combined_score -= 0.35
                elif cat_low == "seeds" and chunk_topic in ("scheme", "economics"):
                    combined_score -= 0.25
                elif cat_low == "organic" and chunk_topic in ("scheme", "economics"):
                    combined_score -= 0.25
                elif cat_low == "economics" and chunk_topic in ("pest", "disease"):
                    combined_score -= 0.25
                elif cat_low == "modern" and chunk_topic in ("pest", "scheme"):
                    combined_score -= 0.25
                elif cat_low == "weather" and chunk_topic in ("scheme", "fertilizer"):
                    combined_score -= 0.25

            # Crop-specific filtering & affinity boost (including multilingual synonyms)
            crop_matched = False
            if crop_filter:
                cf = crop_filter.lower()
                crop_aliases = CROP_SYNONYMS.get(cf, [cf])

                if any(a in chunk_crop or a in searchable_text for a in crop_aliases):
                    combined_score += 0.22
                    crop_matched = True
                elif chunk_crop and chunk_crop != "general" and cf not in chunk_crop:
                    # Penalize chunks explicitly belonging to a completely different crop
                    combined_score -= 0.28

            # Native-language affinity boost when user queries in Telugu/Hindi and chunk matches
            chunk_lang = (meta.get("language") or "English").strip()
            if preferred_language != "English" and chunk_lang.lower() == preferred_language.lower():
                if sem_score >= 0.12 or lex_score >= 0.12 or crop_matched:
                    combined_score += 0.30

            combined_score = max(0.0, min(1.0, combined_score))

            if combined_score >= threshold:
                seen_text_sigs.add(text_sig)
                item = dict(chunk)
                item["category"] = chunk_topic or "general"
                item["crop"] = chunk_crop or "general"
                item["score"] = round(combined_score, 4)
                item["semantic_score"] = round(sem_score, 4)
                item["lexical_score"] = round(lex_score, 4)
                hybrid_results.append(item)

        # Sort descending by combined hybrid score
        hybrid_results.sort(key=lambda x: x["score"], reverse=True)
        logger.info(f"Hybrid search evaluated {len(all_keys)} items (crop={crop_filter}, topic={category_filter}), returned top {min(top_k, len(hybrid_results))} results.")
        return hybrid_results[:top_k]

