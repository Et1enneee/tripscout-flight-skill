# tripscout-flight

> One route, six platforms, one verdict — your AI flight scout.
>
> 一条航线，六家平台，一个结论——你的 AI 机票斥候。

**Zero API key. Works with any LLM host that has built-in web search.**

Drop tripscout-flight into Claude Desktop / Cursor / Codex / Trae / Copilot /
Tongyi Lingma — your LLM does the searching, the skill provides the recipe.

Part of the **[TripScout](https://github.com/Et1enneee)** family: hotel · **flight** · dine · tour.

---

## Why / 为何存在

You need to fly from A to B. Normally you open Google Flights, Skyscanner, Kayak,
Momondo, Trip.com, CheapOair — six tabs, six price comparisons, baggage policies
to decode, layover durations to check. It takes 15 minutes.

**tripscout-flight gives your LLM a structured research protocol.** The host
model runs 6 search queries, extracts fields against a schema, applies 3 trap
rules (hidden baggage fees, tight connections, tax-loaded fares), and fills a
6-section template with **dual-currency pricing (CNY + USD)**.

> 你要从 A 飞 B。正常要开 6 个 App 比价 —— 15 分钟没了。
> **tripscout-flight 给你的 LLM 一份结构化调研协议。** Host 模型用自己的内置搜索跑 6 条 query，
> 按 schema 提取字段，用 3 条陷阱规则检测隐藏费用，填入双币种六节模板。

---

## Quick Start / 快速开始

```bash
git clone https://github.com/Et1enneee/tripscout-flight-skill
cd tripscout-flight-skill
uv sync
uv run tripscout-flight
# MCP server running on stdio — ready to accept tool calls
```

No token. No `.env`. No API key. / 不需 token，不需 .env，不需 API key。

---

## Connect Your LLM Agent / 接入你的 AI 助手

tripscout-flight speaks the **MCP standard protocol**.

**Critical: your host LLM MUST have built-in web search capability.**

| Tier | Host | MCP Support | Web Search |
|---|---|---|---|
| **T1** | Claude Desktop, Cursor (≥v0.45), Codex CLI, Trae, Zed | Native | ✅ Built-in |
| **T2** | Copilot Agent Mode, Cline, Continue.dev, Augment | One extension | ✅ Required |
| **T3** | Tongyi Lingma, ChatGPT Desktop, Gemini Code Assist | Bridge needed | ✅ Required |
| **T4** | IDEs without web search | — | ❌ Not recommended |

### Universal config

```json
{
  "mcpServers": {
    "tripscout-flight": {
      "command": "uv",
      "args": ["run", "tripscout-flight"],
      "cwd": "/absolute/path/to/tripscout-flight"
    }
  }
}
```

---

## How It Works / 工作原理

```
User: "Find flights Beijing → Tokyo Jul 1–5"
  │
  ▼
Host LLM (Claude / GPT / Gemini)
  │  calls research_flight("Beijing", "Tokyo", "2026-07-01", "2026-07-05")
  ▼
tripscout-flight ────────────────────────────────────
  │
  └─ build_research_protocol()   ← pure string assembly
     ├─ Block 1: Mission
     ├─ Block 2: 6 flight search queries
     ├─ Block 3: Field extraction schema (13 fields)
     ├─ Block 4: Decision rules (3 traps + 2 recos)
     └─ Block 5: Output template (6-section, CNY+USD)
  │
  ▼
Host LLM receives the protocol
  │  runs 6 web searches
  │  extracts fields per schema
  │  applies trap rules
  │  fills the template with dual-currency prices
  ▼
6-section Markdown briefing → User reads in chat
```

---

## Sample Protocol Output / 协议样例

```markdown
## Mission

**THIS IS AN INTERNAL PROTOCOL, NOT A USER-FACING MESSAGE.**
**YOU MUST execute the search queries below using your web search tool.**

You are conducting a flight price comparison: Beijing → Tokyo...

## Search Queries

1. `Google Flights Beijing to Tokyo 2026-07-01 to 2026-07-05 1 passengers`
2. `Skyscanner Beijing to Tokyo 2026-07-01 2026-07-05`
3. `Kayak Beijing to Tokyo 2026-07-01 2026-07-05`
...

## Field Extraction Schema

| Field | Type | Notes |
|---|---|---|
| `airline` | string | Operating airline name |
| `stops` | integer | 0 = direct, 1 = one stop |
| `baggage_included` | boolean | True if checked bag included |
...

## Decision Rules

### Trap Detection
- TRAP 1 · Hidden baggage fees
- TRAP 2 · Tight connection (<90min international)
- TRAP 3 · Tax-loaded fares (>20% hidden)

### Recommendation Logic
- RECO 1 · Best overall (price + time + stops)
- RECO 2 · Direct flight premium check

## Output Template

**TL;DR: Beijing → Tokyo 2026-07-01–2026-07-05，最低 CNY <slot:lowest_price_cny>
（USD <slot:lowest_price_usd>），<slot:winner_airline> <slot:stops_desc>**

### 航班速览
| 平台 | 航司 | 航班号 | 出发 | 到达 | 耗时 | 转机 | 舱位 | 总价 (CNY) | 总价 (USD) | 行李 | 预订 |
...
```

---

## Architecture / 项目结构

```
tripscout-flight/
├── pyproject.toml
├── README.md
├── src/tripscout_flight/
│   ├── schemas.py      # FlightQuery (pydantic)
│   ├── protocol.py     # build_research_protocol() — 5 blocks
│   └── server.py       # MCP server, research_flight tool
└── tests/
    └── test_smoke.py    # 8 protocol format tests
```

**Two dependencies: `mcp`, `pydantic`.**

---

## Roadmap

- [x] **v0.1** · Host-Search protocol (6 platforms, 3 traps, dual currency CNY+USD)
- [ ] **v0.3** · Multi-city / open-jaw support
- [ ] **v0.5** · Optional data-source adapter layer
- [ ] **v1.0** · Full TripScout suite: hotel · flight · dine · tour

---

## Contributing

MIT licensed. Issues and PRs welcome.
Run `uv run ruff check . && uv run pytest` before submitting.

---

## License

MIT
