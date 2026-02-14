import os
from dotenv import load_dotenv
from supabase import create_client
from mcp.server.fastmcp import FastMCP

# ---------------------------------------------------
# Load environment variables
# ---------------------------------------------------

load_dotenv()

SUPABASE_URL = os.getenv("SUPABASE_URL")
SUPABASE_KEY = os.getenv("SUPABASE_KEY")

if not SUPABASE_URL or not SUPABASE_KEY:
    raise ValueError("Supabase credentials are missing in .env file")

supabase = create_client(SUPABASE_URL, SUPABASE_KEY)

# ---------------------------------------------------
# Initialize MCP Server
# ---------------------------------------------------

mcp = FastMCP("financial-server")

# ---------------------------------------------------
# TOOL 1: Get Company By Ticker
# ---------------------------------------------------

@mcp.tool()
def get_company_by_ticker(ticker: str):
    """
    Returns full company details for a given ticker symbol.
    Example: AAPL, MSFT
    """

    if not ticker:
        return {"error": "Ticker is required"}

    response = (
        supabase
        .table("companies")
        .select("*")
        .eq("ticker", ticker.upper())
        .execute()
    )

    if not response.data:
        return {"error": "Company not found"}

    return response.data[0]

# ---------------------------------------------------
# TOOL 2: List All Companies
# ---------------------------------------------------

@mcp.tool()
def list_companies():
    """
    Returns basic information of all companies.
    """

    response = (
        supabase
        .table("companies")
        .select("ticker, name, sector, industry")
        .execute()
    )

    return response.data

# ---------------------------------------------------
# TOOL 3: Get Financial Reports
# ---------------------------------------------------

@mcp.tool()
def get_financial_reports(ticker: str):
    """
    Returns quarterly financial reports for a given company ticker.
    """

    if not ticker:
        return {"error": "Ticker is required"}

    # First get company ID
    company = (
        supabase
        .table("companies")
        .select("id")
        .eq("ticker", ticker.upper())
        .execute()
    )

    if not company.data:
        return {"error": "Company not found"}

    company_id = company.data[0]["id"]

    # Fetch reports
    reports = (
        supabase
        .table("financial_reports")
        .select("*")
        .eq("company_id", company_id)
        .execute()
    )

    return reports.data

# ---------------------------------------------------
# Run MCP Server (stdio mode)
# ---------------------------------------------------

if __name__ == "__main__":
    mcp.run(transport="sse")

