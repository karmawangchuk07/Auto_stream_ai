"""
Knowledge Base (RAG) — Simple keyword retriever with AutoStream product info.
"""

from langchain_core.documents import Document

# ── AutoStream product knowledge ────────────────────────────────────────────

KNOWLEDGE_DOCS = {
    "basic": Document(
        page_content=(
            "AutoStream Basic Plan -- $29/month\n"
            "  - Up to 10 videos per month\n"
            "  - 720p resolution\n"
            "  - Email support (48-hour response)"
        ),
        metadata={"source": "pricing", "plan": "basic"},
    ),
    "pro": Document(
        page_content=(
            "AutoStream Pro Plan -- $79/month\n"
            "  - Unlimited videos\n"
            "  - 4K resolution\n"
            "  - AI-powered captions\n"
            "  - Priority rendering\n"
            "  - Advanced analytics\n"
            "  - 24/7 live support"
        ),
        metadata={"source": "pricing", "plan": "pro"},
    ),
    "refund": Document(
        page_content=(
            "AutoStream Refund Policy: No refunds are issued after 7 days from the "
            "date of purchase. Refund requests within the first 7 days are handled "
            "on a case-by-case basis."
        ),
        metadata={"source": "policy", "topic": "refund"},
    ),
    "support": Document(
        page_content=(
            "AutoStream Support Policy: 24/7 live support is available exclusively "
            "for Pro plan subscribers. Basic plan users have access to email support "
            "with a 48-hour response window."
        ),
        metadata={"source": "policy", "topic": "support"},
    ),
}

# ── Keyword-based retriever (replaces FakeEmbeddings which returned random results) ──

KEYWORD_MAP = {
    "price":   ["basic", "pro"],
    "pricing": ["basic", "pro"],
    "plan":    ["basic", "pro"],
    "cost":    ["basic", "pro"],
    "basic":   ["basic"],
    "pro":     ["pro"],
    "refund":  ["refund"],
    "return":  ["refund"],
    "money":   ["refund"],
    "support": ["support"],
    "help":    ["support"],
    "24/7":    ["support"],
}


def retrieve_context(query: str) -> str:
    """Retrieve knowledge-base docs using keyword matching (always accurate)."""
    query_lower = query.lower()
    matched_keys = set()

    for keyword, doc_keys in KEYWORD_MAP.items():
        if keyword in query_lower:
            matched_keys.update(doc_keys)

    # If no keyword matched, return all docs so the LLM has full context
    if not matched_keys:
        matched_keys = set(KNOWLEDGE_DOCS.keys())

    docs = [KNOWLEDGE_DOCS[k] for k in matched_keys if k in KNOWLEDGE_DOCS]
    if not docs:
        return "No relevant information found in the knowledge base."
    return "\n\n".join(doc.page_content for doc in docs)
