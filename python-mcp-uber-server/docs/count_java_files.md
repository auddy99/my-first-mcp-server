# Tool: `count_java_files`

**Endpoint:** `/count_java_files`

**Description:**  
Returns total Java file counts in the Uber project, categorized by component (controllers, services, pojos, app).

**Usage Example:**
```http
GET /count_java_files
```

**Response:**  
A JSON object with counts per category:
```json
{
  "controllers": 2,
  "services": 5,
  "pojos": 4,
  "app": 1
}
```

**Extending:**  
To count more categories, update the keys in the dictionary in `main.py` and adjust the logic to recognize new folder patterns.