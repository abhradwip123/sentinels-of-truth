# Sentinels of Truth

## Project Description

Sentinels of Truth is a multi-agent system used to verify news claims and maintain a Ground Truth database.

The system takes a claim from the user and checks whether the claim is:

- VERIFIED
- FALSE
- UNCERTAIN

The project uses two agents:

- **Agent Alpha** investigates the claim using web search and gives a verification result.
- **Agent Beta** manages the Ground Truth database, checks duplicate claims, and detects possible contradictions.

The complete workflow is managed using LangGraph. A Streamlit dashboard is used to interact with the system.

---

## Project Objectives

The main objectives of this project are:

1. To verify claims using information from web sources.
2. To classify claims as VERIFIED, FALSE, or UNCERTAIN.
3. To store verified claims in a Ground Truth database.
4. To prevent duplicate claims from being stored.
5. To find semantically similar claims.
6. To detect possible contradictions between new and existing claims.
7. To send possible contradictions for human review.
8. To provide a simple user interface using Streamlit.

---

## Technologies Used

The following technologies and libraries are used:

- Python
- Streamlit
- LangGraph
- Google Gemini API
- Tavily Search API
- SQLite
- ChromaDB
- Python Dotenv

---

## System Architecture

```text
User
  |
  v
Streamlit Dashboard
  |
  v
LangGraph Workflow
  |
  v
Agent Alpha
  |
  |-- Searches the web
  |-- Collects sources
  |-- Verifies the claim
  |
  v
Agent Beta
  |
  |-- Checks exact duplicates
  |-- Checks similar claims
  |-- Checks possible contradictions
  |-- Stores verified facts
  |
  v
SQLite Database + ChromaDB
  |
  v
Final Result