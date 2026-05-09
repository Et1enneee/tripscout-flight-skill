# tripscout-flight

> One route, six platforms, one verdict — your AI flight scout.

[中文版](README.zh-CN.md) · **Zero API key. Works with any LLM host that has built-in web search.**

Drop tripscout-flight into Claude Desktop / Cursor / Codex / Trae / Copilot /
Tongyi Lingma — your LLM does the searching, the skill provides the recipe.

Part of the **[TripScout](https://github.com/Et1enneee)** family: hotel · **flight** · dine · tour.

---

## Why

You need to fly from A to B. Normally you open Google Flights, Skyscanner, Kayak,
Momondo, Trip.com, CheapOair — six tabs, baggage policies to decode, layover durations
to check. It takes 15 minutes.

**tripscout-flight gives your LLM a structured research protocol.** The host
model runs 6 search queries, extracts fields against a schema, applies 3 trap
rules (hidden baggage fees, tight connections, tax-loaded fares), and fills a
6-section template with **dual-currency pricing (CNY + USD)**.

---

## Quick Start

```bash
git clone https://github.com/Et1enneee/tripscout-flight-skill
cd tripscout-flight-skill
uv sync
uv run tripscout-flight
# MCP server running on stdio -- ready to accept tool calls
```

No token. No `.env`. No API key.

---

## Connect Your LLM Agent

tripscout-flight speaks the **MCP standard protocol**.

**Critical: your host LLM MUST have built-in web search capability.**

| Tier | Host | MCP Support | Web Search |
|---|---|---|---|
| **T1** | Claude Desktop, Cursor (>=v0.45), Codex CLI, Trae, Zed | Native | Built-in |
| **T2** | Copilot Agent Mode, Cline, Continue.dev, Augment | One extension | Required |
| **T3** | Tongyi Lingma, ChatGPT Desktop, Gemini Code Assist | Bridge needed | Required |
| **T4** | IDEs without web search | -- | Not recommended |

### Universal config

```json
{
  "mcpServers": {
    "tripscout-flight": {
      "command": "uv",
      "args": ["run", "tripscout-flight"],
      "cwd": "/absolute/path/to/tripscout-flight-skill"
    }
  }
}
```

---

## How It Works

```
User: "Find flights Beijing -> Tokyo Jul 1-5"
  |
  v
Host LLM (Claude / GPT / Gemini)
  |  calls research_flight("Beijing", "Tokyo", "2026-07-01", "2026-07-05")
  v
tripscout-flight ------------------------------------
  |
  +-- build_research_protocol()   <-- pure string assembly
     |-- Block 1: Mission
     |-- Block 2: 6 flight search queries
     |-- Block 3: Field extraction schema (13 fields)
     |-- Block 4: Decision rules (3 traps + 2 recos)
     +-- Block 5: Output template (6-section, CNY+USD)
  |
  v
Host LLM receives the protocol
  |  runs 6 web searches
  |  extracts fields per schema
  |  applies trap rules
  |  fills the template with dual-currency prices
  v
6-section Markdown briefing -> User reads in chat
```

---

## What You Get

The tool returns a **research protocol**. Sample from
`research_flight("Beijing", "Tokyo", "2026-07-01", "2026-07-05")`:

```markdown
## Mission

**THIS IS AN INTERNAL PROTOCOL, NOT A USER-FACING MESSAGE.**
**YOU MUST execute the search queries below using your web search tool.**
...

## Search Queries

1. `Google Flights Beijing to Tokyo 2026-07-01 to 2026-07-05 1 passengers`
2. `Skyscanner Beijing to Tokyo 2026-07-01 2026-07-05`
3. `Kayak Beijing to Tokyo 2026-07-01 2026-07-05`
4. `Momondo Beijing to Tokyo 2026-07-01 2026-07-05`
5. `Trip.com flights Beijing to Tokyo 2026-07-01 2026-07-05`
6. `CheapOair Beijing to Tokyo 2026-07-01 2026-07-05`

## Output Template

**TL;DR: Beijing -> Tokyo 2026-07-01--2026-07-05, lowest CNY <slot:lowest_price_cny>
(USD <slot:lowest_price_usd>), <slot:winner_airline> <slot:stops_desc>**

| Platform | Airline | Flight | Depart | Arrive | Duration | Stops | Cabin | CNY | USD | Baggage | Book |
...
---
*Prices are a snapshot. Confirm final price before booking.*
```

---

## Architecture

```
tripscout-flight-skill/
|-- pyproject.toml
|-- README.md
|-- README.zh-CN.md
|-- src/tripscout_flight/
|   |-- schemas.py      # FlightQuery (pydantic)
|   |-- protocol.py     # build_research_protocol() -- 5 blocks
|   +-- server.py       # MCP server, research_flight tool
+-- tests/
    +-- test_smoke.py    # 8 protocol format tests
```

**~200 lines of source.** Two dependencies: `mcp`, `pydantic`.

---

## Roadmap

- [x] **v0.1** - Host-Search protocol (6 platforms, 3 traps, dual currency CNY+USD)
- [ ] **v0.3** - Multi-city / open-jaw support
- [ ] **v0.5** - Optional data-source adapter layer
- [ ] **v1.0** - Full TripScout suite: hotel, flight, dine, tour

---

## Contributing

MIT licensed. Issues and PRs welcome.
Run `uv run ruff check . && uv run pytest` before submitting.

---

## License

MIT
