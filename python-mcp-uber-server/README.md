# Python MCP Server for Uber Project

This server exposes the Uber Java project as a resource, offering several intentionally designed developer tools via HTTP endpoints. Each endpoint (tool) is documented in the `docs/` folder as a Markdown file.

## Features / Endpoints

- **`/resource_summary`** — Overview of Uber project's main Java categories
- **`/list_java_classes`** — List all (or filtered) Java classes
- **`/search_method`** — Search Java sources for methods by name fragment
- **`/count_java_files`** — Count Java source files by type

## Using the Server

1. **Install dependencies**
   ```bash
   pip install fastapi uvicorn
   ```

2. **Run the server**
   ```bash
   uvicorn main:app --reload
   ```

3. **Access endpoints**  
   Use any HTTP client (browser, curl, Postman, etc.) to query endpoints as described in `docs/*.md`.

## Directory Structure

- `main.py` — Server code with endpoints/tools
- `docs/*.md` — Tool documentation (edit or add to grow toolbox)
- `../Uber/` — The Java project resource (must be present as sibling directory)

## Extending

- **Add new endpoints**: Create new functions in `main.py` using FastAPI @app decorators.
- **Document tools**: Add markdown files in `docs/` for each new tool.
- **Expose new resources**: Point to other resources in this or other projects by updating or adding resource handlers.

---
> *Template designed for easy extension: add your own endpoints, tools, and documentation right alongside these examples!*