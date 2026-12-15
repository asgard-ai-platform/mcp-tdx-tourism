# MCP TDX Tourism

[![PyPI version](https://img.shields.io/pypi/v/mcp-tdx-tourism)](https://pypi.org/project/mcp-tdx-tourism/)
[![Python versions](https://img.shields.io/pypi/pyversions/mcp-tdx-tourism)](https://pypi.org/project/mcp-tdx-tourism/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![GitHub stars](https://img.shields.io/github/stars/asgard-ai-platform/mcp-tdx-tourism)](https://github.com/asgard-ai-platform/mcp-tdx-tourism/stargazers)
[![GitHub issues](https://img.shields.io/github/issues/asgard-ai-platform/mcp-tdx-tourism)](https://github.com/asgard-ai-platform/mcp-tdx-tourism/issues)
[![GitHub last commit](https://img.shields.io/github/last-commit/asgard-ai-platform/mcp-tdx-tourism)](https://github.com/asgard-ai-platform/mcp-tdx-tourism/commits/main)
[![MCP](https://img.shields.io/badge/MCP-compatible-blue)](https://modelcontextprotocol.io/)
[![GitHub release](https://img.shields.io/github/v/release/asgard-ai-platform/mcp-tdx-tourism)](https://github.com/asgard-ai-platform/mcp-tdx-tourism/releases)
[![Publish to PyPI](https://github.com/asgard-ai-platform/mcp-tdx-tourism/actions/workflows/publish.yml/badge.svg)](https://github.com/asgard-ai-platform/mcp-tdx-tourism/actions/workflows/publish.yml)

[繁體中文](README.zh-TW.md)

MCP Server for [TDX (Transport Data eXchange, 運輸資料流通服務平臺)](https://tdx.transportdata.tw/) — **Tourism (POI / Restaurants / Hotels / Events)**.

Taiwan tourism POI database — scenic spots, restaurants, hotels, events, tourist information. 25 tools covering nationwide tourism resources.

Part of the [Asgard AI Platform](https://github.com/asgard-ai-platform) open-source ecosystem.

## What This Does

- **25 tools** exposed over MCP (stdio) that wrap the TDX (Transport Data eXchange) API
- Authenticates to TDX with OAuth2 client credentials (`TDX_CLIENT_ID` / `TDX_CLIENT_SECRET`)

### Use Cases

- **Find scenic spots nearby** — `找附近景點`
- **Restaurant lookup** — `查餐廳`
- **Tourism event calendar** — `活動行事曆`

## Quick Start

### Install

```bash
pip install git+https://github.com/asgard-ai-platform/mcp-tdx-tourism.git
```

Or clone and install locally:

```bash
git clone https://github.com/asgard-ai-platform/mcp-tdx-tourism.git
cd mcp-tdx-tourism
uv venv && source .venv/bin/activate
uv pip install -e .
```

### Configure

1. Register at [TDX Portal](https://tdx.transportdata.tw/register)
2. Go to **會員中心 → API 金鑰** to obtain your `Client ID` / `Client Secret`
3. Set environment variables:

```bash
cp .env.example .env
# Edit .env:
# TDX_CLIENT_ID=your_client_id
# TDX_CLIENT_SECRET=your_client_secret
```

### Run

```bash
python mcp_server.py
```

### Use with Claude Code

After installing, register the server with the entry point `mcp-tdx-tourism`:

```bash
claude mcp add --transport stdio tdx-tourism -e TDX_CLIENT_ID=your_client_id -e TDX_CLIENT_SECRET=your_client_secret -- mcp-tdx-tourism
```

### Use with Claude Desktop

Add to your `claude_desktop_config.json`:

```json
{
  "mcpServers": {
    "tdx-tourism": {
      "command": "uvx",
      "args": ["--from", "git+https://github.com/asgard-ai-platform/mcp-tdx-tourism.git", "mcp-tdx-tourism"],
      "env": {
        "TDX_CLIENT_ID": "your_client_id",
        "TDX_CLIENT_SECRET": "your_client_secret"
      }
    }
  }
}
```

## Tools (25)

This server exposes **25 tools** across the Tourism (POI / Restaurants / Hotels / Events) domain.

Run the server and use `tools/list` MCP method to enumerate them, or see [`mcp_server.py`](mcp_server.py) for the imported modules.

### Tourism (25)

| Tool | Description |
|------|-------------|
| `get_scenic_spot` | 取得觀光景點資料。 |
| `get_restaurant` | 取得觀光餐飲資料。 |
| `get_hotel` | 取得觀光旅館資料。 |
| `get_activity` | 取得觀光活動資料。 |
| `get_taiwan_trip_route` | 取得台灣好行路線資料。 |
| `get_taiwan_trip_stop_of_route` | 取得台灣好行路線站序。 |
| `get_taiwan_trip_schedule` | 取得台灣好行班表。 |
| `get_taiwan_trip_shape` | 取得台灣好行路線線型。 |
| `get_taiwan_trip_daily_timetable` | 取得台灣好行每日時刻表。 |
| `get_taiwan_trip_estimated_time` | 取得台灣好行預估到站時間。 |
| `get_taiwan_trip_realtime_by_frequency` | 取得台灣好行即時動態(A1定時)。 |
| `get_taiwan_trip_realtime_near_stop` | 取得台灣好行即時動態(A2定點)。 |
| `get_taiwan_trip_route_fare` | 取得台灣好行票價。 |
| `get_taiwan_trip_first_last` | 取得台灣好行首末班車資訊。 |
| `get_taiwan_trip_news` | 取得台灣好行最新消息。 |
| `get_taiwan_trip_s2s_travel_time` | 取得台灣好行站間旅行時間。 |
| `get_tourism_attraction` | 取得觀光資料庫景點。可查單一景點、關聯資料或服務時間。 |
| `get_tourism_attraction_fee` | 取得觀光景點門票費用。 |
| `get_tourism_cycling_route` | 取得觀光自行車道或設施資料。 |
| `get_tourism_event` | 取得觀光資料庫活動。 |
| `get_tourism_db_hotel` | 取得觀光資料庫旅館。 |
| `get_tourism_db_restaurant` | 取得觀光資料庫餐廳。可含服務時間。 |
| `get_tourism_nearby` | 取得觀光資料庫附近資源。 |
| `get_tourism_service_site` | 取得旅遊服務據點。 |
| `get_tourism_trail` | 取得觀光步道資料。可含設施。 |

## Testing

```bash
# E2E smoke test (requires real TDX credentials)
TDX_CLIENT_ID=xxx TDX_CLIENT_SECRET=yyy python tests/test_all_tools.py
```

## License

MIT — see [LICENSE](LICENSE)

## See Also

This server is one of several [scenario-focused TDX MCPs](https://github.com/asgard-ai-platform):

- [mcp-tdx-bus](https://github.com/asgard-ai-platform/mcp-tdx-bus) — 公車與客運
- [mcp-tdx-rail](https://github.com/asgard-ai-platform/mcp-tdx-rail) — 軌道運輸
- [mcp-tdx-tourism](https://github.com/asgard-ai-platform/mcp-tdx-tourism) — 觀光
- [mcp-tdx-traffic](https://github.com/asgard-ai-platform/mcp-tdx-traffic) — 路況與路網
- [mcp-tdx-mobility](https://github.com/asgard-ai-platform/mcp-tdx-mobility) — 停車/單車/充電
- [mcp-tdx-airport](https://github.com/asgard-ai-platform/mcp-tdx-airport) — 航空航運
- [mcp-tdx-meta](https://github.com/asgard-ai-platform/mcp-tdx-meta) — 綜合服務（GIS/MaaS/Geocoding 等）
