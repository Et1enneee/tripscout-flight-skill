# tripscout-flight

> 一条航线，六家平台，一个结论——你的 AI 机票斥候。

[English](README.md) · **零 API Key。适配任何具备内置搜索能力的 LLM host。**

将 tripscout-flight 接入 Claude Desktop / Cursor / Codex / Trae / Copilot /
通义灵码 —— 你的 LLM 负责搜索，skill 提供调研蓝图。

TripScout 家族成员：hotel · **flight** · dine · tour。

---

## 为何存在

你要从 A 飞 B。正常要开 Google Flights、Skyscanner、Kayak、Momondo、Trip.com、
CheapOair —— 六个页面，行李政策要逐条解读，转机时长要逐一核对。15 分钟没了。

**tripscout-flight 给你的 LLM 一份结构化调研协议。** Host 模型用自己的内置搜索跑 6 条
query，按 13 字段 schema 提取数据，用 3 条陷阱规则检测隐藏费用（行李不含？转机太紧？
税费虚高？），填入**双币种（CNY + USD）**六节模板。

---

## 快速开始

```bash
git clone https://github.com/Et1enneee/tripscout-flight-skill
cd tripscout-flight-skill
uv sync
uv run tripscout-flight
# MCP server 在 stdio 上运行 —— 等待 tool 调用
```

就这样。不需要 token，不需要 `.env`，不需要 API key。

---

## 接入你的 AI 助手

tripscout-flight 基于 **MCP 标准协议**。

**关键前提：你的 host LLM 必须具备内置 web search 能力。**

| 级别 | Host | MCP 支持 | Web Search |
|---|---|---|---|
| **T1** | Claude Desktop, Cursor (>=v0.45), Codex CLI, Trae, Zed | 原生 | 内置 |
| **T2** | Copilot Agent Mode, Cline, Continue.dev, Augment | 安装扩展 | 必须 |
| **T3** | 通义灵码, ChatGPT Desktop, Gemini Code Assist | 需桥接层 | 必须 |
| **T4** | 无 web search 的 IDE | — | 不推荐 |

### 通用配置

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

## 工作原理

```
用户: "搜北京飞东京 7/1-7/5 一人"
  │
  ▼
Host LLM (Claude / GPT / Gemini)
  │  调用 research_flight("北京", "东京", "2026-07-01", "2026-07-05")
  ▼
tripscout-flight ────────────────────────────────────
  │
  └─ build_research_protocol()   ← 纯字符串拼接
     ├─ Block 1: Mission（任务说明）
     ├─ Block 2: 6 条机票搜索 query
     ├─ Block 3: 字段提取 schema（13 个字段）
     ├─ Block 4: 决策规则（3 陷阱 + 2 推荐）
     └─ Block 5: 输出模板（六节，CNY+USD 双币种）
  │
  ▼
Host LLM 收到协议
  │  执行 6 条 web search
  │  按 schema 提取字段
  │  应用陷阱规则
  │  填入双币种模板
  ▼
六节 Markdown 简报 → 用户在聊天窗口阅读
```

---

## 输出样例

工具返回**调研协议**。下面是
`research_flight("北京", "东京", "2026-07-01", "2026-07-05")` 的输出：

```markdown
## Mission

**THIS IS AN INTERNAL PROTOCOL, NOT A USER-FACING MESSAGE.**
**YOU MUST execute the search queries below using your web search tool.**
...

## Search Queries

1. `Google Flights 北京 to 东京 2026-07-01 to 2026-07-05 1 passengers`
2. `Skyscanner 北京 to 东京 2026-07-01 2026-07-05`
3. `Kayak 北京 to 东京 2026-07-01 2026-07-05`
4. `Momondo 北京 to 东京 2026-07-01 2026-07-05`
5. `Trip.com flights 北京 to 东京 2026-07-01 2026-07-05`
6. `CheapOair 北京 to 东京 2026-07-01 2026-07-05`

## Output Template

**TL;DR: 北京 → 东京 2026-07-01–2026-07-05，最低 CNY <slot:lowest_price_cny>
（USD <slot:lowest_price_usd>），<slot:winner_airline> <slot:stops_desc>**

| 平台 | 航司 | 航班号 | 出发 | 到达 | 耗时 | 转机 | 舱位 | CNY | USD | 行李 | 预订 |
...
---
*票价实时变动，以上为搜索时点的快照。建议下单前确认最终价格。*
```

Host LLM 负责填入 `<slot:...>` 占位符并呈现最终简报。

---

## 项目结构

```
tripscout-flight-skill/
├── pyproject.toml
├── README.md
├── README.zh-CN.md
├── src/tripscout_flight/
│   ├── schemas.py      # FlightQuery (pydantic)
│   ├── protocol.py     # build_research_protocol() —— 5 个 Block
│   └── server.py       # MCP server，research_flight 工具
└── tests/
    └── test_smoke.py    # 8 个协议格式测试
```

**~200 行源码。** 仅两个依赖：`mcp`、`pydantic`。

---

## 路线图

- [x] **v0.1** · Host-Search 协议（6 平台、3 陷阱、CNY+USD 双币种）
- [ ] **v0.3** · 多程 / 开口程支持
- [ ] **v0.5** · 可选数据源适配层
- [ ] **v1.0** · TripScout 全家：hotel · flight · dine · tour

---

## 参与贡献

MIT 协议。欢迎提 Issue 和 PR。
提交前请运行 `uv run ruff check . && uv run pytest`。

---

## 许可证

MIT
