# DealMemory.ai 🧠

A Deal Intelligence agent that shows, side by side, what a **stateless LLM** says versus an agent backed by
**Hindsight (Vectorize)** persistent memory that remembers every objection, competitor, stakeholder and winning rebuttal.
Inference runs on **Groq** (`openai/gpt-oss-120b`, fallback `qwen/qwen3-32b`).

## Quick start (under 5 minutes)

```bash
pip install -r requirements.txt
cp .env.example .env        # fill in HINDSIGHT_API_KEY, HINDSIGHT_BASE_URL, GROQ_API_KEY
streamlit run app.py
```

Demo script:
1. Sidebar: confirm both status lights are green, click **Seed 6 Past Deal Interactions** (wait a few seconds).
2. Tab 1: click a sample objection, press **Generate Strategy**. Compare left (generic) to right (cites Northwind, Crestline, etc.).
3. Tab 2: log a new call (e.g. a new SOC2 win), save, then regenerate in Tab 1 to show live learning.

## Files
| File | Purpose |
|---|---|
| `app.py` | Streamlit UI and orchestration, Groq calls with model fallback |
| `memory.py` | Hindsight `retain` / `recall` wrapper (SDK first, REST fallback) |
| `seed_data.py` | 6 synthetic enterprise deal histories and 2 sample objections |
| `.streamlit/config.toml` | Dark theme |

## Architecture

```mermaid
flowchart LR
    Rep[Sales rep] --> UI[Streamlit UI]
    UI -->|prompt only| G1[Groq LLM: baseline]
    UI -->|query| R[memory.recall]
    R --> H[(Hindsight memory bank)]
    H -->|relevant deal history| R
    R -->|memory + message| G2[Groq LLM: memory-grounded]
    G1 --> L[Left: generic advice]
    G2 --> Rt[Right: cited brief + rebuttal]
    UI -->|call outcome form| T[memory.retain]
    T --> H
```

```
Paste objection --> [Baseline: Groq only] ---------------------> generic advice
                \-> [recall from Hindsight] -> [Groq + memory] -> personalized brief
Log call outcome -> [retain to Hindsight] -> available to the next recall
```

## How persistent memory improves deal execution

- **No re-reading CRM notes.** `recall` pulls the relevant history for this account and for similar deals automatically.
- **Learns what works.** Failed and successful approaches are stored with outcomes, so the agent repeats winning rebuttals
  (e.g. SOC2 report plus a CISO technical call) and avoids losers (e.g. premature discounting).
- **Cross-deal pattern transfer.** A pricing objection against HubSpot today benefits from how Crestline and Lumen played out.
- **Compounding value.** Every logged call makes the next brief sharper; a stateless model starts from zero every time.

## Notes
- Set `HINDSIGHT_BANK_ID` to isolate demo data. Memory processing is asynchronous, so give seeding a few seconds.
- If Hindsight's SDK signature differs in your installed version, `memory.py` falls back to the REST endpoints automatically.
- Errors from either service are shown inline instead of crashing the app.
