import json
import math
import os
from typing import List, Dict, Any

import google.generativeai as genai
os.environ["GOOGLE_API_KEY"] = "AIzaSyAA3AaopDr0FPO6fGNoBLlPqnk9fhorXuI"
genai.configure(api_key=os.environ["GOOGLE_API_KEY"])

MODEL_NAME = "models/text-embedding-004"
EMBEDDINGS_PATH = "scrapping/embeddings.json"


def _configure_api() -> None:
	"""Configure the Gemini client using the GOOGLE_API_KEY env var."""
	api_key = os.environ.get("GOOGLE_API_KEY")
	if not api_key:
		raise RuntimeError("GOOGLE_API_KEY environment variable is not set")
	genai.configure(api_key=api_key)


def _embed_text(text: str) -> List[float]:
	"""Generate an embedding vector for the given text."""
	response = genai.embed_content(
		model=MODEL_NAME,
		content=text,
		task_type="retrieval_query",  # query embedding must not include a title
	)
	return response["embedding"]


def _cosine_similarity(a: List[float], b: List[float]) -> float:
	"""Compute cosine similarity between two vectors."""
	dot = sum(x * y for x, y in zip(a, b))
	norm_a = math.sqrt(sum(x * x for x in a))
	norm_b = math.sqrt(sum(y * y for y in b))
	if norm_a == 0 or norm_b == 0:
		return 0.0
	return dot / (norm_a * norm_b)


def load_embeddings(path: str = EMBEDDINGS_PATH) -> List[Dict[str, Any]]:
	"""Load embeddings from disk."""
	if not os.path.exists(path):
		raise FileNotFoundError(f"Embeddings file not found at {path}")
	with open(path, "r", encoding="utf-8") as f:
		return json.load(f)


def retrieve(query: str, top_k: int = 2, embeddings_path: str = EMBEDDINGS_PATH) -> List[Dict[str, Any]]:
	"""Return top_k most similar chunks for the given query."""
	_configure_api()
	embeddings = load_embeddings(embeddings_path)
	if not embeddings:
		return []

	query_vector = _embed_text(query)

	scored = []
	for item in embeddings:
		score = _cosine_similarity(query_vector, item["embedding"])
		scored.append({
			"id": item.get("id"),
			"text": item.get("text", ""),
			"score": score,
		})

	scored.sort(key=lambda x: x["score"], reverse=True)
	return scored[:top_k]


def get_top_Results(user_query: str, top_k: int = 2) -> None:
	results = retrieve(user_query, top_k=top_k)

	if not results:
		print("No embeddings found or retrieval failed.")
	else:
		return results

