"""Lightweight retriever helper for Agno or other callers.

Import `rag_query` and pass a user query to get the top-K chunks as text.
This wraps the `retrieve` function from tool.py.
"""

from typing import List

from retriver_Tool import retrieve


def rag_query(query: str, top_k: int = 5) -> str:
	"""Return the top_k retrieved chunks as a printable string."""
	try:
		results = retrieve(query, top_k=top_k)
	except Exception as exc:  # surface any retrieval issue without crashing caller
		return f"Retriever failed: {exc}"

	if not results:
		return "No results found."

	lines: List[str] = []
	for idx, item in enumerate(results, start=1):
		text = item.get("text", "")
		score = item.get("score", 0.0)
		lines.append(f"{idx}. (score={score:.4f}) {text}")

	return "\n".join(lines)


__all__ = ["rag_query"]
