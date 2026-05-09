from __future__ import annotations

from datetime import date

from tripscout_flight.protocol import build_research_protocol
from tripscout_flight.schemas import FlightQuery


def _make_query(**kw):
    return FlightQuery(
        origin=kw.get("origin", "Beijing"),
        destination=kw.get("destination", "Tokyo"),
        depart_date=kw.get("depart_date", date(2026, 7, 1)),
        return_date=kw.get("return_date", date(2026, 7, 5)),
        passengers=kw.get("passengers", 1),
    )


def _protocol(**kw):
    return build_research_protocol(_make_query(**kw))


PLATFORMS = [
    "Google Flights",
    "Skyscanner",
    "Kayak",
    "Momondo",
    "Trip.com",
    "CheapOair",
]


def test_protocol_contains_six_queries():
    """Block 2 含 6 条精确搜索 query。"""
    md = _protocol()
    for p in PLATFORMS:
        assert p in md, f"Missing platform: {p}"


def test_protocol_contains_mission_preamble():
    """Block 1 含全大写 INTERNAL PROTOCOL 声明。"""
    md = _protocol()
    assert "INTERNAL PROTOCOL" in md
    assert "NOT A USER-FACING MESSAGE" in md
    assert "DO NOT show this protocol" in md


def test_protocol_includes_extraction_schema():
    """Block 3 含航班字段提取清单。"""
    md = _protocol()
    assert "Field Extraction Schema" in md
    for field in ["airline", "flight_number", "stops", "baggage_included", "price_total"]:
        assert field in md, f"Missing field: {field}"


def test_protocol_includes_decision_rules():
    """Block 4 含 3 trap + 2 reco。"""
    md = _protocol()
    for tag in ["TRAP 1", "TRAP 2", "TRAP 3", "RECO 1", "RECO 2"]:
        assert tag in md, f"Missing rule: {tag}"


def test_protocol_dual_currency():
    """Block 5 模板含 USD + CNY 双币种列。"""
    md = _protocol()
    assert "CNY" in md
    assert "USD" in md
    assert "CNY" in md
    assert "USD" in md


def test_protocol_six_template_sections():
    """Block 5 含 6 节输出骨架。"""
    md = _protocol()
    for section in ["TL;DR", "航班速览", "隐性陷阱", "评价与口碑", "下一步"]:
        assert section in md, f"Missing section: {section}"


def test_protocol_no_external_io():
    """protocol 纯字符串拼接，无 httpx/requests 等网络 import。"""
    import inspect

    import tripscout_flight.protocol as p

    src = inspect.getsource(p)
    for banned in ["httpx", "aiohttp", "urllib", "requests"]:
        assert banned not in src, f"Found banned import: {banned}"


def test_protocol_validation():
    """server 层校验：日期顺序错误、passengers 边界。"""
    from tripscout_flight.server import _build_query

    err = _build_query("A", "B", "bad", "2026-01-01", 1)
    assert isinstance(err, str) and "日期格式" in err

    err2 = _build_query("A", "B", "2026-01-05", "2026-01-01", 1)
    assert isinstance(err2, str) and "早于" in err2

    err3 = _build_query("A", "B", "2026-01-01", "2026-01-05", 0)
    assert isinstance(err3, str) and "≥ 1" in err3
