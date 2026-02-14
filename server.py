from mcp.server.fastmcp import FastMCP
from supabase import create_client
from dotenv import load_dotenv
from pydantic import BaseModel, Field, ValidationError
from typing import List, Optional
import os

# =============================
# Environment Setup
# =============================

load_dotenv()

SUPABASE_URL = os.getenv("SUPABASE_URL")
SUPABASE_KEY = os.getenv("SUPABASE_KEY")

if not SUPABASE_URL or not SUPABASE_KEY:
    raise ValueError("Supabase credentials missing in .env")

supabase = create_client(SUPABASE_URL, SUPABASE_KEY)

# =============================
# MCP Initialization
# =============================

mcp = FastMCP("Financial MCP Server")

# =============================
# Structured Error Response
# =============================

def error_response(error_type: str, message: str):
    return {
        "error": {
            "type": error_type,
            "message": message
        }
    }

# =============================
# Validation Schemas
# =============================

class TickerInput(BaseModel):
    ticker: str = Field(..., min_length=1, max_length=10)

class CompareInput(BaseModel):
    tickers: List[str]

class SectorInput(BaseModel):
    sector: str

class StockHistoryInput(BaseModel):
    ticker: str
    limit: Optional[int] = Field(default=30, ge=1, le=100)

# =============================
# Tools
# =============================

@mcp.tool()
def get_company_by_ticker(ticker: str):
    try:
        validated = TickerInput(ticker=ticker)
    except ValidationError as e:
        return error_response("validation_error", str(e))

    data = supabase.table("companies") \
        .select("*") \
        .eq("ticker", validated.ticker.upper()) \
        .execute().data

    if not data:
        return error_response("not_found", "Company not found")

    return data


@mcp.tool()
def search_companies(limit: int = 20):
    limit = min(limit, 100)
    data = supabase.table("companies") \
        .select("*") \
        .range(0, limit - 1) \
        .execute().data

    return data


@mcp.tool()
def get_financial_report(ticker: str):
    try:
        validated = TickerInput(ticker=ticker)
    except ValidationError as e:
        return error_response("validation_error", str(e))

    company = supabase.table("companies") \
        .select("id") \
        .eq("ticker", validated.ticker.upper()) \
        .execute().data

    if not company:
        return error_response("not_found", "Company not found")

    company_id = company[0]["id"]

    reports = supabase.table("financial_reports") \
        .select("*") \
        .eq("company_id", company_id) \
        .execute().data

    return reports


@mcp.tool()
def compare_companies(tickers: list[str]):
    try:
        validated = CompareInput(tickers=tickers)
    except ValidationError as e:
        return error_response("validation_error", str(e))

    data = supabase.table("companies") \
        .select("*") \
        .in_("ticker", [t.upper() for t in validated.tickers]) \
        .execute().data

    return data


@mcp.tool()
def get_stock_price_history(ticker: str, limit: int = 30):
    try:
        validated = StockHistoryInput(ticker=ticker, limit=limit)
    except ValidationError as e:
        return error_response("validation_error", str(e))

    company = supabase.table("companies") \
        .select("id") \
        .eq("ticker", validated.ticker.upper()) \
        .execute().data

    if not company:
        return error_response("not_found", "Company not found")

    company_id = company[0]["id"]

    prices = supabase.table("stock_prices") \
        .select("*") \
        .eq("company_id", company_id) \
        .order("date", desc=True) \
        .range(0, validated.limit - 1) \
        .execute().data

    return prices


@mcp.tool()
def get_analyst_ratings(ticker: str):
    try:
        validated = TickerInput(ticker=ticker)
    except ValidationError as e:
        return error_response("validation_error", str(e))

    company = supabase.table("companies") \
        .select("id") \
        .eq("ticker", validated.ticker.upper()) \
        .execute().data

    if not company:
        return error_response("not_found", "Company not found")

    company_id = company[0]["id"]

    ratings = supabase.table("analyst_ratings") \
        .select("*") \
        .eq("company_id", company_id) \
        .execute().data

    return ratings


@mcp.tool()
def get_sector_overview(sector: str):
    try:
        validated = SectorInput(sector=sector)
    except ValidationError as e:
        return error_response("validation_error", str(e))

    data = supabase.table("companies") \
        .select("market_cap") \
        .eq("sector", validated.sector) \
        .execute().data

    if not data:
        return error_response("not_found", "Sector not found")

    avg_market_cap = sum(d["market_cap"] for d in data) / len(data)

    return {
        "sector": validated.sector,
        "company_count": len(data),
        "average_market_cap": avg_market_cap
    }

# =============================
# Run Server
# =============================

if __name__ == "__main__":
    # Supports both stdio and SSE
    mcp.run(transport="sse")
