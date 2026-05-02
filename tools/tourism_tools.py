"""
TDX 觀光資訊工具模組

涵蓋：
- v2 Tourism 基礎（景點/餐廳/旅館/活動） (1-4)
- v2 Tourism Bus 台灣好行 (5-18)
- 觀光資訊資料庫 OData V2 (19-30)

共 30 個工具
"""

from typing import Optional

from pydantic import Field
from mcp.types import ToolAnnotations

from app import mcp
from tools.base_tool import api_get


# ===========================================================================
# v2 Tourism 基礎 (1-4)
# ===========================================================================

@mcp.tool(annotations=ToolAnnotations(readOnlyHint=True, openWorldHint=True))
def get_scenic_spot(
    city: Optional[str] = Field(default=None, description="縣市代碼。不填查全臺。"),
    top: Optional[int] = Field(default=None, description="限制回傳筆數"),
    skip: Optional[int] = Field(default=None, description="跳過前N筆"),
    select: Optional[str] = Field(default=None, description="挑選欄位"),
    filter_expr: Optional[str] = Field(default=None, description="OData $filter"),
    orderby: Optional[str] = Field(default=None, description="OData $orderby"),
    service: str = Field(default="basic", description="服務層級"),
) -> dict:
    """取得觀光景點資料。"""
    suffix = f"/{city}" if city else ""
    return api_get(f"/v2/Tourism/ScenicSpot{suffix}", service=service, top=top, skip=skip, select=select, filter_expr=filter_expr, orderby=orderby)


@mcp.tool(annotations=ToolAnnotations(readOnlyHint=True, openWorldHint=True))
def get_restaurant(
    city: Optional[str] = Field(default=None, description="縣市代碼。不填查全臺。"),
    top: Optional[int] = Field(default=None, description="限制回傳筆數"),
    skip: Optional[int] = Field(default=None, description="跳過前N筆"),
    select: Optional[str] = Field(default=None, description="挑選欄位"),
    filter_expr: Optional[str] = Field(default=None, description="OData $filter"),
    orderby: Optional[str] = Field(default=None, description="OData $orderby"),
    service: str = Field(default="basic", description="服務層級"),
) -> dict:
    """取得觀光餐飲資料。"""
    suffix = f"/{city}" if city else ""
    return api_get(f"/v2/Tourism/Restaurant{suffix}", service=service, top=top, skip=skip, select=select, filter_expr=filter_expr, orderby=orderby)


@mcp.tool(annotations=ToolAnnotations(readOnlyHint=True, openWorldHint=True))
def get_hotel(
    city: Optional[str] = Field(default=None, description="縣市代碼。不填查全臺。"),
    top: Optional[int] = Field(default=None, description="限制回傳筆數"),
    skip: Optional[int] = Field(default=None, description="跳過前N筆"),
    select: Optional[str] = Field(default=None, description="挑選欄位"),
    filter_expr: Optional[str] = Field(default=None, description="OData $filter"),
    orderby: Optional[str] = Field(default=None, description="OData $orderby"),
    service: str = Field(default="basic", description="服務層級"),
) -> dict:
    """取得觀光旅館資料。"""
    suffix = f"/{city}" if city else ""
    return api_get(f"/v2/Tourism/Hotel{suffix}", service=service, top=top, skip=skip, select=select, filter_expr=filter_expr, orderby=orderby)


@mcp.tool(annotations=ToolAnnotations(readOnlyHint=True, openWorldHint=True))
def get_activity(
    city: Optional[str] = Field(default=None, description="縣市代碼。不填查全臺。"),
    top: Optional[int] = Field(default=None, description="限制回傳筆數"),
    skip: Optional[int] = Field(default=None, description="跳過前N筆"),
    select: Optional[str] = Field(default=None, description="挑選欄位"),
    filter_expr: Optional[str] = Field(default=None, description="OData $filter"),
    orderby: Optional[str] = Field(default=None, description="OData $orderby"),
    service: str = Field(default="basic", description="服務層級"),
) -> dict:
    """取得觀光活動資料。"""
    suffix = f"/{city}" if city else ""
    return api_get(f"/v2/Tourism/Activity{suffix}", service=service, top=top, skip=skip, select=select, filter_expr=filter_expr, orderby=orderby)


# ===========================================================================
# v2 Tourism Bus 台灣好行 (5-18)
# ===========================================================================

def _taiwan_trip(resource, name=None, *, service="basic", **kw):
    suffix = f"/{name}" if name else ""
    return api_get(f"/v2/Tourism/Bus/{resource}/TaiwanTrip{suffix}", service=service, **kw)


@mcp.tool(annotations=ToolAnnotations(readOnlyHint=True, openWorldHint=True))
def get_taiwan_trip_route(
    taiwan_trip_name: Optional[str] = Field(default=None, description="台灣好行路線名稱"),
    top: Optional[int] = Field(default=None, description="限制回傳筆數"),
    skip: Optional[int] = Field(default=None, description="跳過前N筆"),
    select: Optional[str] = Field(default=None, description="挑選欄位"),
    filter_expr: Optional[str] = Field(default=None, description="OData $filter"),
    orderby: Optional[str] = Field(default=None, description="OData $orderby"),
    service: str = Field(default="basic", description="服務層級"),
) -> dict:
    """取得台灣好行路線資料。"""
    return _taiwan_trip("Route", taiwan_trip_name, service=service, top=top, skip=skip, select=select, filter_expr=filter_expr, orderby=orderby)


@mcp.tool(annotations=ToolAnnotations(readOnlyHint=True, openWorldHint=True))
def get_taiwan_trip_stop_of_route(
    taiwan_trip_name: Optional[str] = Field(default=None, description="台灣好行路線名稱"),
    top: Optional[int] = Field(default=None, description="限制回傳筆數"),
    skip: Optional[int] = Field(default=None, description="跳過前N筆"),
    select: Optional[str] = Field(default=None, description="挑選欄位"),
    filter_expr: Optional[str] = Field(default=None, description="OData $filter"),
    orderby: Optional[str] = Field(default=None, description="OData $orderby"),
    service: str = Field(default="basic", description="服務層級"),
) -> dict:
    """取得台灣好行路線站序。"""
    return _taiwan_trip("StopOfRoute", taiwan_trip_name, service=service, top=top, skip=skip, select=select, filter_expr=filter_expr, orderby=orderby)


@mcp.tool(annotations=ToolAnnotations(readOnlyHint=True, openWorldHint=True))
def get_taiwan_trip_schedule(
    taiwan_trip_name: Optional[str] = Field(default=None, description="台灣好行路線名稱"),
    top: Optional[int] = Field(default=None, description="限制回傳筆數"),
    skip: Optional[int] = Field(default=None, description="跳過前N筆"),
    select: Optional[str] = Field(default=None, description="挑選欄位"),
    filter_expr: Optional[str] = Field(default=None, description="OData $filter"),
    orderby: Optional[str] = Field(default=None, description="OData $orderby"),
    service: str = Field(default="basic", description="服務層級"),
) -> dict:
    """取得台灣好行班表。"""
    return _taiwan_trip("Schedule", taiwan_trip_name, service=service, top=top, skip=skip, select=select, filter_expr=filter_expr, orderby=orderby)


@mcp.tool(annotations=ToolAnnotations(readOnlyHint=True, openWorldHint=True))
def get_taiwan_trip_shape(
    taiwan_trip_name: Optional[str] = Field(default=None, description="台灣好行路線名稱"),
    top: Optional[int] = Field(default=None, description="限制回傳筆數"),
    skip: Optional[int] = Field(default=None, description="跳過前N筆"),
    select: Optional[str] = Field(default=None, description="挑選欄位"),
    filter_expr: Optional[str] = Field(default=None, description="OData $filter"),
    orderby: Optional[str] = Field(default=None, description="OData $orderby"),
    service: str = Field(default="basic", description="服務層級"),
) -> dict:
    """取得台灣好行路線線型。"""
    return _taiwan_trip("Shape", taiwan_trip_name, service=service, top=top, skip=skip, select=select, filter_expr=filter_expr, orderby=orderby)


@mcp.tool(annotations=ToolAnnotations(readOnlyHint=True, openWorldHint=True))
def get_taiwan_trip_daily_timetable(
    taiwan_trip_name: Optional[str] = Field(default=None, description="台灣好行路線名稱"),
    top: Optional[int] = Field(default=None, description="限制回傳筆數"),
    skip: Optional[int] = Field(default=None, description="跳過前N筆"),
    select: Optional[str] = Field(default=None, description="挑選欄位"),
    filter_expr: Optional[str] = Field(default=None, description="OData $filter"),
    orderby: Optional[str] = Field(default=None, description="OData $orderby"),
    service: str = Field(default="basic", description="服務層級"),
) -> dict:
    """取得台灣好行每日時刻表。"""
    return _taiwan_trip("DailyTimeTable", taiwan_trip_name, service=service, top=top, skip=skip, select=select, filter_expr=filter_expr, orderby=orderby)


@mcp.tool(annotations=ToolAnnotations(readOnlyHint=True, openWorldHint=True))
def get_taiwan_trip_estimated_time(
    taiwan_trip_name: Optional[str] = Field(default=None, description="台灣好行路線名稱"),
    top: Optional[int] = Field(default=None, description="限制回傳筆數"),
    skip: Optional[int] = Field(default=None, description="跳過前N筆"),
    select: Optional[str] = Field(default=None, description="挑選欄位"),
    filter_expr: Optional[str] = Field(default=None, description="OData $filter"),
    orderby: Optional[str] = Field(default=None, description="OData $orderby"),
    service: str = Field(default="basic", description="服務層級"),
) -> dict:
    """取得台灣好行預估到站時間。"""
    return _taiwan_trip("EstimatedTimeOfArrival", taiwan_trip_name, service=service, top=top, skip=skip, select=select, filter_expr=filter_expr, orderby=orderby)


@mcp.tool(annotations=ToolAnnotations(readOnlyHint=True, openWorldHint=True))
def get_taiwan_trip_realtime_by_frequency(
    taiwan_trip_name: Optional[str] = Field(default=None, description="台灣好行路線名稱"),
    top: Optional[int] = Field(default=None, description="限制回傳筆數"),
    skip: Optional[int] = Field(default=None, description="跳過前N筆"),
    select: Optional[str] = Field(default=None, description="挑選欄位"),
    filter_expr: Optional[str] = Field(default=None, description="OData $filter"),
    orderby: Optional[str] = Field(default=None, description="OData $orderby"),
    service: str = Field(default="basic", description="服務層級"),
) -> dict:
    """取得台灣好行即時動態(A1定時)。"""
    return _taiwan_trip("RealTimeByFrequency", taiwan_trip_name, service=service, top=top, skip=skip, select=select, filter_expr=filter_expr, orderby=orderby)


@mcp.tool(annotations=ToolAnnotations(readOnlyHint=True, openWorldHint=True))
def get_taiwan_trip_realtime_near_stop(
    taiwan_trip_name: Optional[str] = Field(default=None, description="台灣好行路線名稱"),
    top: Optional[int] = Field(default=None, description="限制回傳筆數"),
    skip: Optional[int] = Field(default=None, description="跳過前N筆"),
    select: Optional[str] = Field(default=None, description="挑選欄位"),
    filter_expr: Optional[str] = Field(default=None, description="OData $filter"),
    orderby: Optional[str] = Field(default=None, description="OData $orderby"),
    service: str = Field(default="basic", description="服務層級"),
) -> dict:
    """取得台灣好行即時動態(A2定點)。"""
    return _taiwan_trip("RealTimeNearStop", taiwan_trip_name, service=service, top=top, skip=skip, select=select, filter_expr=filter_expr, orderby=orderby)


@mcp.tool(annotations=ToolAnnotations(readOnlyHint=True, openWorldHint=True))
def get_taiwan_trip_route_fare(
    taiwan_trip_name: Optional[str] = Field(default=None, description="台灣好行路線名稱"),
    top: Optional[int] = Field(default=None, description="限制回傳筆數"),
    skip: Optional[int] = Field(default=None, description="跳過前N筆"),
    select: Optional[str] = Field(default=None, description="挑選欄位"),
    filter_expr: Optional[str] = Field(default=None, description="OData $filter"),
    orderby: Optional[str] = Field(default=None, description="OData $orderby"),
    service: str = Field(default="basic", description="服務層級"),
) -> dict:
    """取得台灣好行票價。"""
    return _taiwan_trip("RouteFare", taiwan_trip_name, service=service, top=top, skip=skip, select=select, filter_expr=filter_expr, orderby=orderby)


@mcp.tool(annotations=ToolAnnotations(readOnlyHint=True, openWorldHint=True))
def get_taiwan_trip_first_last(
    taiwan_trip_name: Optional[str] = Field(default=None, description="台灣好行路線名稱"),
    top: Optional[int] = Field(default=None, description="限制回傳筆數"),
    skip: Optional[int] = Field(default=None, description="跳過前N筆"),
    select: Optional[str] = Field(default=None, description="挑選欄位"),
    filter_expr: Optional[str] = Field(default=None, description="OData $filter"),
    orderby: Optional[str] = Field(default=None, description="OData $orderby"),
    service: str = Field(default="basic", description="服務層級"),
) -> dict:
    """取得台灣好行首末班車資訊。"""
    return _taiwan_trip("FirstLastTripInfo", taiwan_trip_name, service=service, top=top, skip=skip, select=select, filter_expr=filter_expr, orderby=orderby)


@mcp.tool(annotations=ToolAnnotations(readOnlyHint=True, openWorldHint=True))
def get_taiwan_trip_news(
    top: Optional[int] = Field(default=None, description="限制回傳筆數"),
    skip: Optional[int] = Field(default=None, description="跳過前N筆"),
    select: Optional[str] = Field(default=None, description="挑選欄位"),
    filter_expr: Optional[str] = Field(default=None, description="OData $filter"),
    orderby: Optional[str] = Field(default=None, description="OData $orderby"),
    service: str = Field(default="basic", description="服務層級"),
) -> dict:
    """取得台灣好行最新消息。"""
    return _taiwan_trip("News", service=service, top=top, skip=skip, select=select, filter_expr=filter_expr, orderby=orderby)


@mcp.tool(annotations=ToolAnnotations(readOnlyHint=True, openWorldHint=True))
def get_taiwan_trip_s2s_travel_time(
    top: Optional[int] = Field(default=None, description="限制回傳筆數"),
    skip: Optional[int] = Field(default=None, description="跳過前N筆"),
    select: Optional[str] = Field(default=None, description="挑選欄位"),
    filter_expr: Optional[str] = Field(default=None, description="OData $filter"),
    orderby: Optional[str] = Field(default=None, description="OData $orderby"),
    service: str = Field(default="basic", description="服務層級"),
) -> dict:
    """取得台灣好行站間旅行時間。"""
    return api_get("/v2/Tourism/Bus/S2TravelTime/TaiwanTrip", service=service, top=top, skip=skip, select=select, filter_expr=filter_expr, orderby=orderby)


# ===========================================================================
# 觀光資訊資料庫 OData V2 (19-30)
# ===========================================================================

def _tourism_db(resource, resource_id=None, suffix="", *, service="tourism", **kw):
    path = f"/service/odata/V2/Tourism/{resource}"
    if resource_id:
        path += f"/{resource_id}"
    path += suffix
    return api_get(path, service=service, **kw)


@mcp.tool(annotations=ToolAnnotations(readOnlyHint=True, openWorldHint=True))
def get_tourism_attraction(
    attraction_id: Optional[str] = Field(default=None, description="景點ID"),
    include_relations: bool = Field(default=False, description="是否包含關聯資料"),
    include_service_time: bool = Field(default=False, description="是否包含服務時間"),
    top: Optional[int] = Field(default=None, description="限制回傳筆數"),
    skip: Optional[int] = Field(default=None, description="跳過前N筆"),
    select: Optional[str] = Field(default=None, description="挑選欄位"),
    filter_expr: Optional[str] = Field(default=None, description="OData $filter"),
    orderby: Optional[str] = Field(default=None, description="OData $orderby"),
    service: str = Field(default="tourism", description="服務層級"),
) -> dict:
    """取得觀光資料庫景點。可查單一景點、關聯資料或服務時間。"""
    if attraction_id and include_relations:
        return _tourism_db("Attraction", attraction_id, "/Relations", service=service, top=top, skip=skip, select=select, filter_expr=filter_expr, orderby=orderby)
    if attraction_id and include_service_time:
        return _tourism_db("Attraction", attraction_id, "/ServiceTime", service=service, top=top, skip=skip, select=select, filter_expr=filter_expr, orderby=orderby)
    suffix = "/ServiceTime" if include_service_time and not attraction_id else ""
    return _tourism_db("Attraction", attraction_id, suffix, service=service, top=top, skip=skip, select=select, filter_expr=filter_expr, orderby=orderby)


@mcp.tool(annotations=ToolAnnotations(readOnlyHint=True, openWorldHint=True))
def get_tourism_attraction_fee(
    attraction_id: Optional[str] = Field(default=None, description="景點ID"),
    top: Optional[int] = Field(default=None, description="限制回傳筆數"),
    skip: Optional[int] = Field(default=None, description="跳過前N筆"),
    select: Optional[str] = Field(default=None, description="挑選欄位"),
    filter_expr: Optional[str] = Field(default=None, description="OData $filter"),
    orderby: Optional[str] = Field(default=None, description="OData $orderby"),
    service: str = Field(default="tourism", description="服務層級"),
) -> dict:
    """取得觀光景點門票費用。"""
    return _tourism_db("AttractionFee", attraction_id, service=service, top=top, skip=skip, select=select, filter_expr=filter_expr, orderby=orderby)


@mcp.tool(annotations=ToolAnnotations(readOnlyHint=True, openWorldHint=True))
def get_tourism_cycling_route(
    cycling_route_id: Optional[str] = Field(default=None, description="自行車道ID"),
    include_facility: bool = Field(default=False, description="是否查詢自行車道設施"),
    top: Optional[int] = Field(default=None, description="限制回傳筆數"),
    skip: Optional[int] = Field(default=None, description="跳過前N筆"),
    select: Optional[str] = Field(default=None, description="挑選欄位"),
    filter_expr: Optional[str] = Field(default=None, description="OData $filter"),
    orderby: Optional[str] = Field(default=None, description="OData $orderby"),
    service: str = Field(default="tourism", description="服務層級"),
) -> dict:
    """取得觀光自行車道或設施資料。"""
    resource = "CyclingRouteFacility" if include_facility else "CyclingRoute"
    return _tourism_db(resource, cycling_route_id, service=service, top=top, skip=skip, select=select, filter_expr=filter_expr, orderby=orderby)


@mcp.tool(annotations=ToolAnnotations(readOnlyHint=True, openWorldHint=True))
def get_tourism_event(
    event_id: Optional[str] = Field(default=None, description="活動ID"),
    top: Optional[int] = Field(default=None, description="限制回傳筆數"),
    skip: Optional[int] = Field(default=None, description="跳過前N筆"),
    select: Optional[str] = Field(default=None, description="挑選欄位"),
    filter_expr: Optional[str] = Field(default=None, description="OData $filter"),
    orderby: Optional[str] = Field(default=None, description="OData $orderby"),
    service: str = Field(default="tourism", description="服務層級"),
) -> dict:
    """取得觀光資料庫活動。"""
    return _tourism_db("Event", event_id, service=service, top=top, skip=skip, select=select, filter_expr=filter_expr, orderby=orderby)


@mcp.tool(annotations=ToolAnnotations(readOnlyHint=True, openWorldHint=True))
def get_tourism_db_hotel(
    hotel_id: Optional[str] = Field(default=None, description="旅館ID"),
    top: Optional[int] = Field(default=None, description="限制回傳筆數"),
    skip: Optional[int] = Field(default=None, description="跳過前N筆"),
    select: Optional[str] = Field(default=None, description="挑選欄位"),
    filter_expr: Optional[str] = Field(default=None, description="OData $filter"),
    orderby: Optional[str] = Field(default=None, description="OData $orderby"),
    service: str = Field(default="tourism", description="服務層級"),
) -> dict:
    """取得觀光資料庫旅館。"""
    return _tourism_db("Hotel", hotel_id, service=service, top=top, skip=skip, select=select, filter_expr=filter_expr, orderby=orderby)


@mcp.tool(annotations=ToolAnnotations(readOnlyHint=True, openWorldHint=True))
def get_tourism_db_restaurant(
    restaurant_id: Optional[str] = Field(default=None, description="餐廳ID"),
    include_service_time: bool = Field(default=False, description="是否包含服務時間"),
    top: Optional[int] = Field(default=None, description="限制回傳筆數"),
    skip: Optional[int] = Field(default=None, description="跳過前N筆"),
    select: Optional[str] = Field(default=None, description="挑選欄位"),
    filter_expr: Optional[str] = Field(default=None, description="OData $filter"),
    orderby: Optional[str] = Field(default=None, description="OData $orderby"),
    service: str = Field(default="tourism", description="服務層級"),
) -> dict:
    """取得觀光資料庫餐廳。可含服務時間。"""
    suffix = "/ServiceTime" if include_service_time else ""
    return _tourism_db("Restaurant", restaurant_id, suffix, service=service, top=top, skip=skip, select=select, filter_expr=filter_expr, orderby=orderby)


@mcp.tool(annotations=ToolAnnotations(readOnlyHint=True, openWorldHint=True))
def get_tourism_nearby(
    top: Optional[int] = Field(default=None, description="限制回傳筆數"),
    skip: Optional[int] = Field(default=None, description="跳過前N筆"),
    select: Optional[str] = Field(default=None, description="挑選欄位"),
    filter_expr: Optional[str] = Field(default=None, description="OData $filter"),
    orderby: Optional[str] = Field(default=None, description="OData $orderby"),
    service: str = Field(default="tourism", description="服務層級"),
) -> dict:
    """取得觀光資料庫附近資源。"""
    return _tourism_db("Nearby", service=service, top=top, skip=skip, select=select, filter_expr=filter_expr, orderby=orderby)


@mcp.tool(annotations=ToolAnnotations(readOnlyHint=True, openWorldHint=True))
def get_tourism_service_site(
    site_id: Optional[str] = Field(default=None, description="旅遊服務據點ID"),
    top: Optional[int] = Field(default=None, description="限制回傳筆數"),
    skip: Optional[int] = Field(default=None, description="跳過前N筆"),
    select: Optional[str] = Field(default=None, description="挑選欄位"),
    filter_expr: Optional[str] = Field(default=None, description="OData $filter"),
    orderby: Optional[str] = Field(default=None, description="OData $orderby"),
    service: str = Field(default="tourism", description="服務層級"),
) -> dict:
    """取得旅遊服務據點。"""
    return _tourism_db("TourismServiceSite", site_id, service=service, top=top, skip=skip, select=select, filter_expr=filter_expr, orderby=orderby)


@mcp.tool(annotations=ToolAnnotations(readOnlyHint=True, openWorldHint=True))
def get_tourism_trail(
    trail_id: Optional[str] = Field(default=None, description="步道ID"),
    include_facility: bool = Field(default=False, description="是否查詢步道設施"),
    top: Optional[int] = Field(default=None, description="限制回傳筆數"),
    skip: Optional[int] = Field(default=None, description="跳過前N筆"),
    select: Optional[str] = Field(default=None, description="挑選欄位"),
    filter_expr: Optional[str] = Field(default=None, description="OData $filter"),
    orderby: Optional[str] = Field(default=None, description="OData $orderby"),
    service: str = Field(default="tourism", description="服務層級"),
) -> dict:
    """取得觀光步道資料。可含設施。"""
    resource = "TrailFacility" if include_facility else "Trail"
    return _tourism_db(resource, trail_id, service=service, top=top, skip=skip, select=select, filter_expr=filter_expr, orderby=orderby)
