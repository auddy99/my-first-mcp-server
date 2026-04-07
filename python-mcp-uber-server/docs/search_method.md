# Tool: `search_method`

**Endpoint:** `/search_method`

**Description:**  
Searches all Uber Java files for methods whose name contains the provided fragment.

**Query Parameters:**
- `method_name` (required): The (partial or exact) method name to search for.

**Usage Example:**
```http
GET /search_method?method_name=start
```

**Response:**  
A JSON object with an array of results, each containing:
- `file`: Java file (relative path)
- `line`: Line number in file (1-based)
- `content`: Full line of method signature

Example:
```json
{
  "results": [
    {
      "file": "controller/DriverController.java",
      "line": 42,
      "content": "public void startRide() {"
    }
  ]
}
```

**Extending:**  
Adjust the regex in `main.py` for stricter method matching or richer method metadata.