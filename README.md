# Financial MCP Server

## Overview

This project implements a Model Context Protocol (MCP) server
that provides financial tools backed by a Supabase PostgreSQL database.

It demonstrates:

- MCP protocol compliance
- SSE transport support
- Secure Supabase integration
- Input validation (Pydantic)
- Pagination support
- Aggregations
- Structured error responses
- Database indexing awareness

---

## Architecture

```mermaid
graph TD
    Client --> MCP_Server
    MCP_Server --> Tool_Functions
    Tool_Functions --> Supabase
    Supabase --> PostgreSQL_DB
