"""
rag_index.py - Minimal helper module for MD-file RAG with FAISS for Uber MCP

- Chunks controller_call_graphs.md sensibly by heading or paragraph.
- Uses sentence-transformers/all-MiniLM-L6-v2 via SentenceTransformer.
- Writes index files to ./index/
- Provides: build_index(), load_index(), search_index(query, top_k), and IndexNotBuiltError
"""

import os
import json
import faiss
import numpy as np
from typing import List, Tuple, Dict, Any
from sentence_transformers import SentenceTransformer

MD_PATH = os.path.join(os.path.dirname(__file__), "docs/controller_call_graphs.md")
INDEX_DIR = os.path.join(os.path.dirname(__file__), "index")
EMBEDDINGS_PATH = os.path.join(INDEX_DIR, "embeddings.npy")
METADATA_PATH = os.path.join(INDEX_DIR, "metadata.json")
FAISS_INDEX_PATH = os.path.join(INDEX_DIR, "faiss.index")
EMBED_MODEL_NAME = "all-MiniLM-L6-v2"

class IndexNotBuiltError(Exception):
    pass

def chunk_markdown(md_text: str) -> List[Dict[str, Any]]:
    """
    Splits markdown into chunks using headings ('##', '###') as boundaries.
    Falls back to paragraph splitting if no headings.
    Returns a list of dict with {id, text, start_line, end_line}
    """
    lines = md_text.splitlines()
    chunks = []
    chunk_lines = []
    chunk_start = 0
    heading = None
    for i, line in enumerate(lines):
        if line.strip().startswith('##') or line.strip().startswith('###'):
            # Save previous chunk
            if chunk_lines:
                chunks.append({
                    "id": len(chunks),
                    "text": "\n".join(chunk_lines).strip(),
                    "start_line": chunk_start + 1,
                    "end_line": i
                })
            # Start new chunk
            chunk_lines = [line]
            chunk_start = i
            heading = line.strip()
        else:
            chunk_lines.append(line)
    # Save last chunk
    if chunk_lines:
        chunks.append({
            "id": len(chunks),
            "text": "\n".join(chunk_lines).strip(),
            "start_line": chunk_start + 1,
            "end_line": len(lines)
        })
    # Filter out empty chunks
    return [c for c in chunks if c["text"].strip()]

def build_index(md_path: str = MD_PATH):
    """
    Loads MD file, chunks it, builds embeddings and FAISS index, saves artifacts.
    """
    os.makedirs(INDEX_DIR, exist_ok=True)
    with open(md_path, "r", encoding="utf-8") as f:
        md_text = f.read()
    chunks = chunk_markdown(md_text)
    texts = [chunk["text"] for chunk in chunks]

    model = SentenceTransformer(EMBED_MODEL_NAME)
    embeddings = model.encode(texts, show_progress_bar=True)
    embeddings = np.asarray(embeddings).astype(np.float32)

    faiss_index = faiss.IndexFlatL2(embeddings.shape[1])
    faiss_index.add(embeddings)

    # Save artifacts
    np.save(EMBEDDINGS_PATH, embeddings)
    with open(METADATA_PATH, "w", encoding="utf-8") as mf:
        json.dump(chunks, mf, indent=2, ensure_ascii=False)
    faiss.write_index(faiss_index, FAISS_INDEX_PATH)

def load_index():
    """
    Loads embeddings, metadata, and FAISS index from disk.
    Raises IndexNotBuiltError if files are missing.
    """
    if not (os.path.exists(EMBEDDINGS_PATH) and os.path.exists(METADATA_PATH) and os.path.exists(FAISS_INDEX_PATH)):
        raise IndexNotBuiltError("Index is not built. Please run build_index.py.")
    embeddings = np.load(EMBEDDINGS_PATH)
    with open(METADATA_PATH, "r", encoding="utf-8") as mf:
        metadata = json.load(mf)
    faiss_index = faiss.read_index(FAISS_INDEX_PATH)
    model = SentenceTransformer(EMBED_MODEL_NAME)
    return embeddings, metadata, faiss_index, model

def search_index(query: str, top_k: int = 5) -> List[Dict[str, Any]]:
    """
    Embeds query, searches FAISS, returns top_k (chunk+metadata)
    Each result dict has: "score", "chunk" (text), "metadata" (chunk fields)
    """
    try:
        _, metadata, faiss_index, model = load_index()
    except IndexNotBuiltError:
        raise
    query_vec = model.encode([query]).astype(np.float32)
    D, I = faiss_index.search(query_vec, top_k)
    results = []
    for score, idx in zip(D[0], I[0]):
        if idx < 0 or idx >= len(metadata):
            continue
        chunk = metadata[idx]
        results.append({
            "score": float(score),
            "chunk": chunk["text"],
            "metadata": {k: v for k, v in chunk.items() if k != "text"}
        })
    return results

# Minimal helper for MCP tool to check index existence:
def index_available() -> bool:
    return all(os.path.exists(p) for p in [EMBEDDINGS_PATH, METADATA_PATH, FAISS_INDEX_PATH])