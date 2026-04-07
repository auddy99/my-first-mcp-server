"""
Leave Management MCP Server (in-memory)

Features:
- Check leave balance
- View team calendar

Data resets on restart. Seeded with demo employees on startup.

Run with:
    python leave_management_mcp.py
"""

from datetime import date, timedelta
from mcp.server.fastmcp import FastMCP

mcp = FastMCP("LeaveManagement", json_response=True)

# ── In-memory data store ───────────────────────────────────────────────────────

EMPLOYEES = {
    # Directors
    "E001": {"name": "Carol Williams",  "manager_id": None},      # CEO
    "E002": {"name": "James Patel",     "manager_id": "E001"},    # Engineering Director
    "E003": {"name": "Sandra Okafor",   "manager_id": "E001"},    # HR Director
    "E004": {"name": "Michael Torres",  "manager_id": "E001"},    # Product Director

    # Engineering team (reports to E002)
    "E005": {"name": "Alice Johnson",   "manager_id": "E002"},
    "E006": {"name": "Bob Smith",       "manager_id": "E002"},
    "E007": {"name": "David Lee",       "manager_id": "E002"},
    "E008": {"name": "Priya Nair",      "manager_id": "E002"},
    "E009": {"name": "Tom Nguyen",      "manager_id": "E002"},
    "E010": {"name": "Fatima Hassan",   "manager_id": "E002"},

    # HR team (reports to E003)
    "E011": {"name": "Grace Kim",       "manager_id": "E003"},
    "E012": {"name": "Oliver Brown",    "manager_id": "E003"},
    "E013": {"name": "Amara Diallo",    "manager_id": "E003"},

    # Product team (reports to E004)
    "E014": {"name": "Lena Fischer",    "manager_id": "E004"},
    "E015": {"name": "Raj Mehta",       "manager_id": "E004"},
    "E016": {"name": "Sophie Dubois",   "manager_id": "E004"},
    "E017": {"name": "Chris Andersen",  "manager_id": "E004"},
    "E018": {"name": "Yuki Tanaka",     "manager_id": "E004"},

    # Cross-functional (reports to CEO)
    "E019": {"name": "Daniel Cruz",     "manager_id": "E001"},    # Legal
    "E020": {"name": "Mia Rossi",       "manager_id": "E001"},    # Finance
}

# { employee_id: { leave_type: { "total": int, "used": int } } }
BALANCES = {
    "E001": {"annual": {"total": 30, "used": 5},  "sick": {"total": 12, "used": 0},  "personal": {"total": 5, "used": 1}},
    "E002": {"annual": {"total": 25, "used": 3},  "sick": {"total": 10, "used": 2},  "personal": {"total": 5, "used": 0}},
    "E003": {"annual": {"total": 25, "used": 7},  "sick": {"total": 10, "used": 1},  "personal": {"total": 5, "used": 3}},
    "E004": {"annual": {"total": 25, "used": 4},  "sick": {"total": 10, "used": 0},  "personal": {"total": 5, "used": 2}},
    "E005": {"annual": {"total": 20, "used": 3},  "sick": {"total": 10, "used": 1},  "personal": {"total": 3, "used": 0}},
    "E006": {"annual": {"total": 20, "used": 5},  "sick": {"total": 10, "used": 2},  "personal": {"total": 3, "used": 1}},
    "E007": {"annual": {"total": 20, "used": 0},  "sick": {"total": 10, "used": 4},  "personal": {"total": 3, "used": 0}},
    "E008": {"annual": {"total": 20, "used": 8},  "sick": {"total": 10, "used": 0},  "personal": {"total": 3, "used": 2}},
    "E009": {"annual": {"total": 20, "used": 2},  "sick": {"total": 10, "used": 3},  "personal": {"total": 3, "used": 0}},
    "E010": {"annual": {"total": 20, "used": 10}, "sick": {"total": 10, "used": 1},  "personal": {"total": 3, "used": 3}},
    "E011": {"annual": {"total": 20, "used": 1},  "sick": {"total": 10, "used": 0},  "personal": {"total": 3, "used": 1}},
    "E012": {"annual": {"total": 20, "used": 6},  "sick": {"total": 10, "used": 2},  "personal": {"total": 3, "used": 0}},
    "E013": {"annual": {"total": 20, "used": 0},  "sick": {"total": 10, "used": 5},  "personal": {"total": 3, "used": 2}},
    "E014": {"annual": {"total": 20, "used": 4},  "sick": {"total": 10, "used": 1},  "personal": {"total": 3, "used": 0}},
    "E015": {"annual": {"total": 20, "used": 2},  "sick": {"total": 10, "used": 0},  "personal": {"total": 3, "used": 1}},
    "E016": {"annual": {"total": 20, "used": 9},  "sick": {"total": 10, "used": 3},  "personal": {"total": 3, "used": 0}},
    "E017": {"annual": {"total": 20, "used": 0},  "sick": {"total": 10, "used": 0},  "personal": {"total": 3, "used": 0}},
    "E018": {"annual": {"total": 20, "used": 5},  "sick": {"total": 10, "used": 2},  "personal": {"total": 3, "used": 2}},
    "E019": {"annual": {"total": 22, "used": 3},  "sick": {"total": 10, "used": 1},  "personal": {"total": 4, "used": 0}},
    "E020": {"annual": {"total": 22, "used": 7},  "sick": {"total": 10, "used": 0},  "personal": {"total": 4, "used": 1}},
}

# List of leave entries
# { employee_id, leave_type, start_date, end_date, status }
LEAVES = [
    {"employee_id": "E005", "leave_type": "annual",   "start_date": "2025-07-01", "end_date": "2025-07-03", "status": "approved"},
    {"employee_id": "E006", "leave_type": "sick",     "start_date": "2025-07-10", "end_date": "2025-07-10", "status": "approved"},
    {"employee_id": "E007", "leave_type": "sick",     "start_date": "2025-07-07", "end_date": "2025-07-09", "status": "approved"},
    {"employee_id": "E008", "leave_type": "annual",   "start_date": "2025-07-14", "end_date": "2025-07-25", "status": "approved"},
    {"employee_id": "E009", "leave_type": "personal", "start_date": "2025-07-04", "end_date": "2025-07-04", "status": "approved"},
    {"employee_id": "E010", "leave_type": "annual",   "start_date": "2025-08-01", "end_date": "2025-08-15", "status": "approved"},
    {"employee_id": "E005", "leave_type": "personal", "start_date": "2025-08-05", "end_date": "2025-08-05", "status": "pending"},
    {"employee_id": "E006", "leave_type": "annual",   "start_date": "2025-08-18", "end_date": "2025-08-22", "status": "pending"},
    {"employee_id": "E011", "leave_type": "annual",   "start_date": "2025-07-21", "end_date": "2025-07-25", "status": "approved"},
    {"employee_id": "E012", "leave_type": "personal", "start_date": "2025-07-11", "end_date": "2025-07-11", "status": "approved"},
    {"employee_id": "E013", "leave_type": "sick",     "start_date": "2025-07-02", "end_date": "2025-07-04", "status": "approved"},
    {"employee_id": "E014", "leave_type": "annual",   "start_date": "2025-07-28", "end_date": "2025-08-01", "status": "approved"},
    {"employee_id": "E015", "leave_type": "personal", "start_date": "2025-07-18", "end_date": "2025-07-18", "status": "pending"},
    {"employee_id": "E016", "leave_type": "annual",   "start_date": "2025-08-04", "end_date": "2025-08-08", "status": "approved"},
    {"employee_id": "E017", "leave_type": "sick",     "start_date": "2025-07-15", "end_date": "2025-07-16", "status": "approved"},
    {"employee_id": "E018", "leave_type": "annual",   "start_date": "2025-07-07", "end_date": "2025-07-11", "status": "approved"},
    {"employee_id": "E019", "leave_type": "personal", "start_date": "2025-07-25", "end_date": "2025-07-25", "status": "approved"},
    {"employee_id": "E020", "leave_type": "annual",   "start_date": "2025-08-11", "end_date": "2025-08-15", "status": "pending"},
    {"employee_id": "E002", "leave_type": "annual",   "start_date": "2025-09-01", "end_date": "2025-09-05", "status": "approved"},
    {"employee_id": "E003", "leave_type": "personal", "start_date": "2025-07-30", "end_date": "2025-07-30", "status": "approved"},
]

# ── Tools ──────────────────────────────────────────────────────────────────────

@mcp.tool()
def check_leave_balance(employee_id: str) -> dict:
    """
    Check the current leave balance for an employee.

    Args:
        employee_id: The employee's ID (e.g. E001)
    """
    if employee_id not in EMPLOYEES:
        return {"success": False, "error": f"Employee '{employee_id}' not found."}

    balances = BALANCES.get(employee_id, {})
    breakdown = [
        {
            "leave_type": lt,
            "total_days": v["total"],
            "used_days":  v["used"],
            "remaining":  v["total"] - v["used"],
        }
        for lt, v in balances.items()
    ]

    return {
        "employee_id": employee_id,
        "name": EMPLOYEES[employee_id]["name"],
        "balances": breakdown,
    }


@mcp.tool()
def get_team_calendar(
    manager_id: str,
    from_date: str = "",
    to_date: str = "",
) -> dict:
    """
    View approved and pending leave for all employees reporting to a manager.

    Args:
        manager_id: The manager's employee ID (e.g. E003)
        from_date: Start of range in YYYY-MM-DD format (defaults to today)
        to_date: End of range in YYYY-MM-DD format (defaults to 30 days from today)
    """
    if manager_id not in EMPLOYEES:
        return {"success": False, "error": f"Manager '{manager_id}' not found."}

    from_d = date.fromisoformat(from_date) if from_date else date.today()
    to_d   = date.fromisoformat(to_date)   if to_date   else date.today() + timedelta(days=30)

    direct_reports = [
        eid for eid, emp in EMPLOYEES.items()
        if emp["manager_id"] == manager_id
    ]

    results = []
    for leave in LEAVES:
        if leave["employee_id"] not in direct_reports:
            continue
        if leave["status"] not in ("approved", "pending"):
            continue
        start = date.fromisoformat(leave["start_date"])
        end   = date.fromisoformat(leave["end_date"])
        if end < from_d or start > to_d:
            continue
        results.append({
            **leave,
            "employee_name": EMPLOYEES[leave["employee_id"]]["name"],
        })

    results.sort(key=lambda x: x["start_date"])

    return {
        "manager": EMPLOYEES[manager_id]["name"],
        "period": {"from": str(from_d), "to": str(to_d)},
        "team_size": len(direct_reports),
        "leaves": results,
        "count": len(results),
    }


@mcp.tool()
def list_employees() -> dict:
    """List all employees and their managers."""
    return {
        "employees": [
            {
                "id": eid,
                "name": emp["name"],
                "manager": EMPLOYEES[emp["manager_id"]]["name"] if emp["manager_id"] else None,
            }
            for eid, emp in EMPLOYEES.items()
        ]
    }


# ── Resources ──────────────────────────────────────────────────────────────────

@mcp.resource("employee://{employee_id}/balance")
def balance_resource(employee_id: str) -> str:
    """Leave balance for an employee."""
    import json
    return json.dumps(check_leave_balance(employee_id), indent=2)


@mcp.resource("team://{manager_id}/calendar")
def calendar_resource(manager_id: str) -> str:
    """30-day team calendar for a manager."""
    import json
    return json.dumps(get_team_calendar(manager_id), indent=2)


# ── Prompts ────────────────────────────────────────────────────────────────────

@mcp.prompt()
def balance_summary_prompt(employee_id: str) -> str:
    """Summarise leave balance for an employee in plain English."""
    return (
        f"Use check_leave_balance for employee {employee_id} and summarise their "
        f"remaining leave in a friendly, easy-to-read format. Highlight any leave "
        f"types where they have 2 or fewer days remaining."
    )


@mcp.prompt()
def team_calendar_prompt(manager_id: str) -> str:
    """Summarise upcoming team leave for a manager."""
    return (
        f"Use get_team_calendar for manager {manager_id} to retrieve the next 30 days "
        f"of team leave. Present it as a clear schedule grouped by employee, noting any "
        f"days where multiple team members are off simultaneously."
    )


# ── Entry point ────────────────────────────────────────────────────────────────

if __name__ == "__main__":
    print("Starting Leave Management MCP Server (in-memory)...")
    print("Transport: streamable-http  →  http://localhost:8000")
    mcp.run(transport="streamable-http")