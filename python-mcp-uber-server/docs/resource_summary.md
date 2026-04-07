# Tool: `resource_summary`

**Endpoint:** `/resource_summary`

**Description:**  
Returns a categorized summary of Uber resource directories and Java files:  
- controllers  
- services  
- pojos  
- app classes

**Usage Example:**
```http
GET /resource_summary
```

**Response:**  
A JSON object with each type as a list of Java file paths.

**Extending:**  
Add new categories in `main.py` as needed. Edit response keys to extend.