# Tool: `list_java_classes`

**Endpoint:** `/list_java_classes`

**Description:**  
Lists all Java classes found in the Uber project.  
Optional filter by subdirectory (e.g., "controller", "pojo", "service").

**Query Parameters:**
- `subdir` (optional): String fragment, only include Java classes if the parent folder path contains this (case-insensitive).

**Usage Example:**
```http
GET /list_java_classes
GET /list_java_classes?subdir=pojo
```

**Response:**  
A JSON object like:  
```json
{
  "java_classes": [
    "controller/DriverController.java",
    "pojo/Driver.java"
    // ...
  ]
}
```

**Extending:**  
Modify `main.py` to refine class listings or add new query parameters.