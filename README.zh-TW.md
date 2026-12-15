# mcp-tdx-tourism

[![PyPI version](https://img.shields.io/pypi/v/mcp-tdx-tourism)](https://pypi.org/project/mcp-tdx-tourism/)
[![Python](https://img.shields.io/pypi/pyversions/mcp-tdx-tourism)](https://pypi.org/project/mcp-tdx-tourism/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![GitHub release](https://img.shields.io/github/v/release/asgard-ai-platform/mcp-tdx-tourism)](https://github.com/asgard-ai-platform/mcp-tdx-tourism/releases)
[![Publish to PyPI](https://github.com/asgard-ai-platform/mcp-tdx-tourism/actions/workflows/publish.yml/badge.svg)](https://github.com/asgard-ai-platform/mcp-tdx-tourism/actions/workflows/publish.yml)
[![MCP](https://img.shields.io/badge/MCP-compatible-blue)](https://modelcontextprotocol.io/)

[TDX 運輸資料流通服務平臺](https://tdx.transportdata.tw/) MCP Server — **觀光（景點/餐廳/旅館/活動）**。

台灣觀光 POI 資料庫 — 景點、餐廳、旅館、活動、遊客資訊。共 25 個工具涵蓋全國觀光資源。

[English](README.md)

[Asgard AI Platform](https://github.com/asgard-ai-platform) 開源生態系的一部分。

## 使用情境

- **找附近景點** — `Find scenic spots nearby`
- **查餐廳** — `Restaurant lookup`
- **活動行事曆** — `Tourism event calendar`

## 快速開始

### 安裝

```bash
pip install git+https://github.com/asgard-ai-platform/mcp-tdx-tourism.git
```

或 clone 後在本機安裝：

```bash
git clone https://github.com/asgard-ai-platform/mcp-tdx-tourism.git
cd mcp-tdx-tourism
uv venv && source .venv/bin/activate
uv pip install -e .
```

### 設定

1. 至 [TDX 註冊頁](https://tdx.transportdata.tw/register) 註冊會員
2. 進入「會員中心 → API 金鑰」取得 `Client ID` / `Client Secret`
3. 設定環境變數：

```bash
cp .env.example .env
# Edit .env:
# TDX_CLIENT_ID=your_client_id
# TDX_CLIENT_SECRET=your_client_secret
```

### 啟動

```bash
python mcp_server.py
```

### 搭配 Claude Code 使用

安裝後，以入口指令 `mcp-tdx-tourism` 註冊 server：

```bash
claude mcp add --transport stdio tdx-tourism -e TDX_CLIENT_ID=your_client_id -e TDX_CLIENT_SECRET=your_client_secret -- mcp-tdx-tourism
```

### 搭配 Claude Desktop 使用

加入 `claude_desktop_config.json`：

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

## 工具（25）

本 server 提供 **25 個工具**，涵蓋 觀光（景點/餐廳/旅館/活動） 範疇。

啟動 server 後可透過 MCP 的 `tools/list` 方法列舉，或參考 [`mcp_server.py`](mcp_server.py) 中匯入的模組。

### Tourism (25)

| 工具 | 說明 |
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

## 測試

```bash
# E2E 煙霧測試（需真實 TDX 憑證）
TDX_CLIENT_ID=xxx TDX_CLIENT_SECRET=yyy python tests/test_all_tools.py
```

## 授權

MIT — 詳見 [LICENSE](LICENSE)

## 相關套件

本 server 是一系列以情境為導向的 TDX MCP 之一：

- [mcp-tdx-bus](https://github.com/asgard-ai-platform/mcp-tdx-bus) — 公車與客運
- [mcp-tdx-rail](https://github.com/asgard-ai-platform/mcp-tdx-rail) — 軌道運輸
- [mcp-tdx-tourism](https://github.com/asgard-ai-platform/mcp-tdx-tourism) — 觀光
- [mcp-tdx-traffic](https://github.com/asgard-ai-platform/mcp-tdx-traffic) — 路況與路網
- [mcp-tdx-mobility](https://github.com/asgard-ai-platform/mcp-tdx-mobility) — 停車/單車/充電
- [mcp-tdx-airport](https://github.com/asgard-ai-platform/mcp-tdx-airport) — 航空航運
- [mcp-tdx-meta](https://github.com/asgard-ai-platform/mcp-tdx-meta) — 綜合服務（GIS/MaaS/Geocoding 等）
