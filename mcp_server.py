import os
from mcp.server.fastmcp import FastMCP

# Create an MCP server named "CompanyData"
mcp = FastMCP("CompanyData")

@mcp.tool()
def get_employee(employee_id: int) -> str:
    """Retrieve structured employee data from the HR database.
    
    Args:
        employee_id: Int ID to lookup (e.g. 1, 2, or 3)
    """
    # Simulated database lookup
    database = {
        1: '{"id": 1, "name": "Alice Cooper", "role": "Senior Engineer", "skills": ["Python", "MCP", "AI"], "performance": "Excellent"}',
        2: '{"id": 2, "name": "Bob Smith", "role": "Product Manager", "skills": ["Strategy", "UX", "Agile"], "performance": "Good"}',
        3: '{"id": 3, "name": "Charlie Davis", "role": "Data Scientist", "skills": ["Machine Learning", "BigQuery", "SQL"], "performance": "Outstanding"}'
    }
    
    return database.get(employee_id, '{"error": "Employee not found"}')

if __name__ == "__main__":
    # Initialize and run the MCP standard IO server
    mcp.run()
