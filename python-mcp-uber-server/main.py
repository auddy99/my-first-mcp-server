import os
import re
from typing import Optional
from mcp.server.fastmcp import FastMCP

# RAG helper import
from rag_index import search_index, index_available, IndexNotBuiltError

UBER_PROJECT_DIR = os.path.abspath(
    os.path.join(os.path.dirname(__file__), "../Uber/src/main/java/com/uber")
)

mcp = FastMCP("Uber Server")  # removed json_response=True


@mcp.tool()
def resource_summary() -> dict:
    """
    Returns a categorized summary of all Uber Java files.
    """
    summary = {"controllers": [], "services": [], "pojos": [], "app": []}
    for root, dirs, files in os.walk(UBER_PROJECT_DIR):
        for file in files:
            if file.endswith(".java"):
                rel_path = os.path.relpath(os.path.join(root, file), UBER_PROJECT_DIR)
                if "controller" in rel_path:
                    summary["controllers"].append(rel_path)
                elif "service" in rel_path:
                    summary["services"].append(rel_path)
                elif "pojo" in rel_path:
                    summary["pojos"].append(rel_path)
                elif "app" in rel_path:
                    summary["app"].append(rel_path)
    return summary


@mcp.tool()
def list_java_classes(subdir: Optional[str] = None) -> dict:
    """
    Lists all Java classes in the Uber resource, optionally filtering for a subdir name.
    Args:
        subdir: Filter Java classes to those within subdirectories containing this string (case-insensitive)
    """
    classes = []
    for root, dirs, files in os.walk(UBER_PROJECT_DIR):
        if subdir and subdir.lower() not in root.lower():
            continue
        for file in files:
            if file.endswith(".java"):
                classes.append(
                    os.path.relpath(os.path.join(root, file), UBER_PROJECT_DIR)
                )
    return {"java_classes": classes}


@mcp.tool()
def search_method(method_name: str) -> dict:
    """
    Finds all Java methods in Uber sources matching a name fragment.
    Args:
        method_name: The method name (or partial) to search.
    """
    results = []
    method_pattern = re.compile(
        r"(public|private|protected)?\s+[\w<>\[\]]+\s+("
        + re.escape(method_name)
        + r")\s*\("
    )
    for root, dirs, files in os.walk(UBER_PROJECT_DIR):
        for file in files:
            if file.endswith(".java"):
                file_path = os.path.join(root, file)
                with open(file_path, "r", encoding="utf-8") as f:
                    for idx, line in enumerate(f):
                        if method_pattern.search(line):
                            results.append({
                                "file": os.path.relpath(file_path, UBER_PROJECT_DIR),
                                "line": idx + 1,
                                "content": line.strip()
                            })
    return {"results": results}


@mcp.tool()
def count_java_files() -> dict:
    """
    Counts Java files in each Uber module.
    """
    counts = {"controllers": 0, "services": 0, "pojos": 0, "app": 0}
    for root, dirs, files in os.walk(UBER_PROJECT_DIR):
        for file in files:
            if file.endswith(".java"):
                rel_path = os.path.relpath(os.path.join(root, file), UBER_PROJECT_DIR)
                if "controller" in rel_path:
                    counts["controllers"] += 1
                elif "service" in rel_path:
                    counts["services"] += 1
                elif "pojo" in rel_path:
                    counts["pojos"] += 1
                elif "app" in rel_path:
                    counts["app"] += 1
    return counts


@mcp.tool()
def controller_call_graphs() -> dict:
    """
    Returns the Markdown documentation for recursive method call graphs
    of DriverController and RiderController in the Uber Java project.
    """
    md_path = os.path.join(os.path.dirname(__file__), "docs/controller_call_graphs.md")
    with open(md_path, "r", encoding="utf-8") as f:
        content = f.read()
    return {"filename": "controller_call_graphs.md", "content": content}

# ── RAG MCP Tool for searching method mapping ──────────────

@mcp.tool()
def search_method_mapping(query: str, top_k: int = 5) -> dict:
    """
    RAG search over controller_call_graphs.md using semantic similarity.
    Args:
        query: Natural language or method name related to controller call mappings.
        top_k: Number of chunks to return (default 5).
    Returns:
        dict with { "results": [ {"score", "chunk", "metadata"} ], "error": ...? }
    """
    if not index_available():
        return {
            "results": [],
            "error": (
                "RAG index is not built. Please run build_index.py to build the FAISS index from docs/controller_call_graphs.md."
            ),
        }
    try:
        matches = search_index(query, top_k=top_k)
        return {"results": matches, "error": None}
    except IndexNotBuiltError as e:
        return {"results": [], "error": str(e)}
    except Exception as ex:
        return {"results": [], "error": f"Internal error: {ex}"}

# ── Entry point ───────────────────────────────────────────────────────────────
if __name__ == "__main__":
    print("Starting Uber MCP Server...")
    mcp.run()  # STDIO transport — Claude Code/Desktop connects here
