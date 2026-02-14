# Financial MCP Server

## Overview

This project implements a Model Context Protocol (MCP) server using Python.

The server connects to a Supabase PostgreSQL database that stores
dummy financial data such as:

- Companies
- Financial reports
- Stock prices
- Analyst ratings

The MCP server exposes structured tools that allow AI systems
(e.g., Claude Desktop, Cursor, or any MCP-compatible client)
to securely query this financial data.

--------------------------------------------------

## What is MCP?

Model Context Protocol (MCP) is a standard that allows AI models
to safely call backend tools.

Instead of generating fake data, the AI can:
- Call tools
- Fetch real data
- Return structured responses

This project demonstrates:
- Tool definition
- Secure database querying
- Input validation
- SSE transport support

--------------------------------------------------

## Tools Implemented

### 1. get_company_by_ticker
Fetches company details using stock ticker (e.g., AAPL).

### 2. list_companies
Returns a list of companies with optional limit.

### 3. get_financial_reports
Returns quarterly financial reports for a company.

--------------------------------------------------

## Tech Stack

- Python 3.11
- MCP Python SDK
- Supabase PostgreSQL
- FastAPI (SSE transport)
- dotenv for environment management

--------------------------------------------------

## Project Structure

mcp-server/
│
├── server.py            # MCP server entry point
├── seed_data.py         # Script to insert dummy data
├── requirements.txt     # Python dependencies
├── .env                 # Environment variables (not committed)
└── README.md

--------------------------------------------------

## Database

The database contains:

- 20+ companies
- 80+ financial reports
- 500+ stock price records
- Analyst ratings

All data is dummy but realistic.

--------------------------------------------------

## Setup Instructions

1. Clone the repository

2. Create virtual environment:
   python -m venv venv

3. Activate environment:
   venv\Scripts\activate

4. Install dependencies:
   pip install -r requirements.txt

5. Create a .env file:

   SUPABASE_URL=your_project_url
   SUPABASE_KEY=your_anon_key

6. Run the server:
   python server.py

Server will run on:
http://127.0.0.1:8000

--------------------------------------------------

## Security Practices

- No hardcoded secrets
- Uses environment variables
- Parameterized database queries
- Input validation on tool parameters
- SSE transport supported

--------------------------------------------------

## Neha Patnamshetty