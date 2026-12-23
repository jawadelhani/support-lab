# Technical report

## Architecture and tool permissions
```mermaid
flowchart TD
  UI[Streamlit] --> W[n8n webhook + validation] --> R[recall] --> C[Intent classifier] --> S{Switch}
  S -->|order status| L[get_order_status] --> O[Order agent]
  S -->|FAQ / product issue| K[Knowledge agent]
  S -->|refund / escalation| Q[request_review]
  O -. only tool .-> P[policy]
  K -. only tool .-> P
  O --> M[remember] --> Out[Reply]
  K --> M
  Q --> M
  R & L & P & Q & M --> DB[(MCP server + SQLite)]
```
Identity, order lookup and writes are fixed workflow steps. Each agent can call only `policy`.
The topic limit per agent (shipping vs. returns/damage) is set by its prompt, not enforced.

## Design notes
- Turns and cases are unique on (customer, event). Replay reuses both; a new Send is a new event.
- Fatima and Ahmed get different answers because `get_order_status` checks ownership and
  `recall` filters by customer before similarity. A prompt alone cannot guarantee either.
- A keyword rule backs up the classifier for explicit refund and human requests.
- Each new case stores a short summary and a frustration flag.

## Versions
Python 3.12, Node 24, n8n 2.50.18, mcp 1.30.0, requests 2.34.2, streamlit 1.69.0.
Model IDs from `ollama list`: ______

## Test results
Checked during development with a **fake stand-in for Ollama** (not the real models):
4 unit tests pass; order isolation, asking for an order number, invalid input (HTTP 400),
stable case reference on replay, retry message with MCP stopped, and policy-only agent tools.
Not checked: real classification, reply wording, semantic recall quality, the Streamlit screen.

Real-model results: see the table in README.md.

## Recall comparison (Assignment 3)
| Method | Time (s) | Kept the A101 fact? |
|---|---|---|
| Recent only | | |
| Semantic | | |
| Summarized | | |

Observations: ______
