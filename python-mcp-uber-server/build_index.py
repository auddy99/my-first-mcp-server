"""
build_index.py - Index the controller_call_graphs.md file for RAG queries.

Usage:
    python build_index.py

This will (re)build the FAISS vector index and chunk metadata from docs/controller_call_graphs.md.
All generated artifacts are saved to ./index/
"""

from rag_index import build_index

if __name__ == "__main__":
    build_index()
    print("Index built successfully. Artifacts stored in ./index/")