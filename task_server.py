from mcp.server.fastmcp import FastMCP

mcp = FastMCP("task-tracker")

tasks_db: dict[str, dict] = {
    "TASK-1": {"title": "Update onboarding docs", "status": "in_progress", "assignee": "alice"},
    "TASK-2": {"title": "Fix login timeout", "status": "done", "assignee": "bob"},
    "TASK-3": {"title": "Add MCP integration", "status": "todo", "assignee": "carol"},
}

@mcp.tool()
def search_tasks(query: str) -> list[dict]:
    """Search tasks by title keyword."""
    return [
        {"id": tid, **task}
        for tid, task in tasks_db.items()
        if query.lower() in task["title"].lower()
    ]

@mcp.tool()
def get_tasks_by_status(status: str) -> list[dict]:
    """Get all tasks with a given status (todo, in_progress, done)."""
    return [
        {"id": tid, **task}
        for tid, task in tasks_db.items()
        if task["status"] == status
    ]

if __name__ == "__main__":
    mcp.run()