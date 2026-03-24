from mcp.server.fastmcp import FastMCP
from datetime import datetime

mcp = FastMCP("document-db")

# In-memory document store (swap for a real DB in production)
document_db: dict[str, dict] = {
    "doc1": {
        "title": "Q1 Report",
        "content": "Revenue grew 15% year-over-year...",
        "date": "2025-01-15",
        "author": "Finance",
    },
    "doc2": {
        "title": "Product Roadmap",
        "content": "Key initiatives for H2 include...",
        "date": "2025-02-20",
        "author": "Product",
    },
}


@mcp.tool()
def search_documents(query: str) -> list[dict]:
    """Search documents by title. Returns matching document IDs and titles."""
    return [
        {"id": doc_id, "title": doc["title"]}
        for doc_id, doc in document_db.items()
        if query.lower() in doc["title"].lower()
    ]


@mcp.tool()
def get_document(doc_id: str) -> dict:
    """Retrieve a document by its ID. Returns the full document including content."""
    if doc_id not in document_db:
        return {"error": f"Document '{doc_id}' not found"}
    return {"id": doc_id, **document_db[doc_id]}


@mcp.tool()
def create_document(title: str, content: str, author: str) -> dict:
    """Create a new document in the database."""
    doc_id = f"doc{len(document_db) + 1}"
    document_db[doc_id] = {
        "title": title,
        "content": content,
        "date": datetime.now().strftime("%Y-%m-%d"),
        "author": author,
    }
    return {"id": doc_id, **document_db[doc_id]}


if __name__ == "__main__":
    mcp.run()