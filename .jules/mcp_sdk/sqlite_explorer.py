import os
import sys
from .mcp_client import call_mcp_tool

# Auto-configured path from earlier environment setup
PROJECT_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))

SERVER_COMMAND = "python3"
SERVER_ARGS = [os.path.join(PROJECT_ROOT, ".jules", "sqlite-explorer-fastmcp-mcp-server", "sqlite_explorer.py")]
SERVER_ENV = {
    "SQLITE_DB_PATH": os.path.join(PROJECT_ROOT, ".jules", "workspace", "test.db")
}

def read_query(query: str):
    """Execute a SELECT query on the database with built-in safety validations."""
    res = call_mcp_tool(SERVER_COMMAND, SERVER_ARGS, SERVER_ENV, "read_query", {"query": query})
    return res

def list_tables():
    """List all available tables in the database with their names."""
    res = call_mcp_tool(SERVER_COMMAND, SERVER_ARGS, SERVER_ENV, "list_tables", {})
    return res

def describe_table(table_name: str):
    """Get detailed schema information for a specific table."""
    res = call_mcp_tool(SERVER_COMMAND, SERVER_ARGS, SERVER_ENV, "describe_table", {"table_name": table_name})
    return res
