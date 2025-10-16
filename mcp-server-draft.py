from mcp.server.fastmcp import FastMCP
from gmail import gmail_create_draft
import os

print("Starting MCP server: AVA")
mcp = FastMCP("AVA")

@mcp.tool()
def write_email_draft(recipient_email: str, subject: str, body: str) -> dict:
    """Create a Gmail draft using recipient, subject, and body."""
    return gmail_create_draft(recipient_email, subject, body)

if __name__ == "__main__":
    print("Launching MCP server on STDIO...")
    mcp.run(transport="stdio")