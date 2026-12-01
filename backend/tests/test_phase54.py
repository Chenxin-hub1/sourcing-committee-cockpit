"""v3 Phase-54：自动提醒只在工作时间发——工作日、参考时区 09:00 以后；周末不发，周一补发。

用户 2026-12-01："提醒时间能不能改在工作时间"；同日定 09:00 柏林时间、周末不发。
逾期标记不受影响，过了半夜照常更新。
"""

from __future__ import annotations

from datetime import datetime

import pytest

from app import logic

# 2026-11-27 周五、11-28 周六、11-29 周日、11-30 周一、12-01 周二


def _at(monkeypatch, iso: str) -> datetime:
    now = datetime.fromisoformat(iso).replace(tzinfo=logic.app_tz())
    monkeypatch.setattr(logic, "na_now", lambda: now)
    return now


def _case(*tasks: dict) -> dict:
    follow_ups = [{"status": "Open", "notifyEmail": "owner@zf.com", "task": t["id"], **t} for t in tasks]
    return logic.mk_case({"id": "C1", "swatId": "SWAT-1", "followUps": follow_ups}, [])


def _settings(**kw) -> dict:
    return {**logic.REMINDER_DEFAULTS, "enabled": True, **kw}


def test_send_window_is_weekdays_from_nine():
    tz = logic.app_tz()
    assert not logic.in_send_window(datetime(2026, 12, 1, 8, 59, tzinfo=tz))
    assert logic.in_send_window(datetime(2026, 12, 1, 9, 0, tzinfo=tz))
    assert logic.in_send_window(datetime(2026, 12, 1, 23, 0, tzinfo=tz))
    assert not logic.in_send_window(datetime(2026, 11, 28, 10, 0, tzinfo=tz))  # 周六
    assert not logic.in_send_window(datetime(2026, 11, 29, 10, 0, tzinfo=tz))  # 周日


def test_before_nine_overdue_is_marked_but_nothing_is_sent(monkeypatch):
    _at(monkeypatch, "2026-12-01T00:30:00")
    case = _case({"id": "FU-1", "dueDate": "2026-11-30"}, {"id": "FU-2", "dueDate": "2026-12-01"})
    settings, log = _settings(), []
    result = logic.run_daily_reminder_check([case], settings, log)
    assert case["followUps"][0]["status"] == "Overdue" and result["overdueMarked"] == 1
    assert result["sent"] == 0 and log == []
    assert settings["lastRunDate"] == "2026-12-01" and settings.get("lastSendDate") is None


def test_at_nine_the_same_day_reminders_go_out_once(monkeypatch):
    _at(monkeypatch, "2026-12-01T00:30:00")
    case = _case({"id": "FU-1", "dueDate": "2026-11-30"}, {"id": "FU-2", "dueDate": "2026-12-01"})
    settings, log = _settings(), []
    logic.run_daily_reminder_check([case], settings, log)
    now = _at(monkeypatch, "2026-12-01T09:00:05")
    assert logic.reminder_check_due(settings, now)  # 半夜跑过，但发送轮还没跑
    result = logic.run_daily_reminder_check([case], settings, log)
    assert result["sent"] == 2
    assert sorted(e["trigger"] for e in log) == ["Due today", "Overdue by 1 day"]
    assert settings["lastSendDate"] == "2026-12-01"
    assert not logic.reminder_check_due(settings, _at(monkeypatch, "2026-12-01T10:00:05"))  # 一天只一轮
    assert logic.run_daily_reminder_check([case], settings, log, force=True)["sent"] == 0  # 每条每天最多一封


def test_weekend_sends_nothing_even_when_forced(monkeypatch):
    _at(monkeypatch, "2026-11-28T10:00:00")
    case = _case({"id": "FU-1", "dueDate": "2026-11-28"}, {"id": "FU-2", "dueDate": "2026-11-20"})
    settings, log = _settings(), []
    result = logic.run_daily_reminder_check([case], settings, log, force=True)
    assert result["sent"] == 0 and log == []
    assert case["followUps"][1]["status"] == "Overdue"  # 周末照样标逾期
    assert not logic.reminder_check_due(settings, _at(monkeypatch, "2026-11-28T15:00:05"))


def test_monday_catches_up_what_fell_on_the_weekend(monkeypatch):
    """overdueEveryDays=7：周六 / 周日按规则该发的，周一各补一封，标题写今天的实际情况；
    周一本来就该发的照发；周末与今天都不该发的不发。"""
    _at(monkeypatch, "2026-11-30T09:00:05")
    case = _case(
        {"id": "FU-SAT", "dueDate": "2026-11-28"},   # 周六到期 → 补成"超期 2 天"
        {"id": "FU-SUN", "dueDate": "2026-11-29"},   # 周日到期 → "超期 1 天"
        {"id": "FU-SAT7", "dueDate": "2026-11-21"},  # 周六正好超期 7 天 → 今天"超期 9 天"
        {"id": "FU-SUN7", "dueDate": "2026-11-22"},  # 周日正好超期 7 天 → 今天"超期 8 天"
        {"id": "FU-MON7", "dueDate": "2026-11-23"},  # 今天正好超期 7 天，照常
        {"id": "FU-THU", "dueDate": "2026-11-26"},   # 周六 / 周日 / 今天都不在提醒日上
        {"id": "FU-NEXT", "dueDate": "2026-12-02"},  # 还没到期
    )
    log: list = []
    result = logic.run_daily_reminder_check([case], _settings(overdueEveryDays=7), log)
    got = {e["taskId"]: e["trigger"] for e in log}
    assert got == {"FU-SAT": "Overdue by 2 days", "FU-SUN": "Overdue by 1 day", "FU-SAT7": "Overdue by 9 days",
                   "FU-SUN7": "Overdue by 8 days", "FU-MON7": "Overdue by 7 days"}
    assert result["sent"] == 5


def test_tuesday_has_no_catch_up(monkeypatch):
    _at(monkeypatch, "2026-12-01T09:00:05")
    case = _case({"id": "FU-SUN", "dueDate": "2026-11-29"})  # 超期 2 天，每 3 天提醒一次 → 今天不该发
    log: list = []
    assert logic.run_daily_reminder_check([case], _settings(overdueEveryDays=3), log)["sent"] == 0


def test_disabled_reminders_still_close_the_send_round(monkeypatch):
    now = _at(monkeypatch, "2026-12-01T09:00:05")
    settings = _settings(enabled=False)
    logic.run_daily_reminder_check([_case({"id": "FU-1", "dueDate": "2026-12-01"})], settings, [])
    assert settings["lastSendDate"] == "2026-12-01" and not logic.reminder_check_due(settings, now)


@pytest.fixture
def admin(api_client):
    r = api_client.post("/api/auth/login", json={"email": "admin@zf.com", "password": "test-admin"})
    assert r.status_code == 200
    return {"X-Session-Token": r.json()["token"]}


def test_saving_settings_outside_working_hours_says_when_they_will_go_out(api_client, admin, monkeypatch):
    _at(monkeypatch, "2026-11-28T10:00:00")
    r = api_client.put("/api/reminder-settings", headers=admin,
                       json={"enabled": True, "overdueEveryDays": 1, "channel": "Email", "alwaysCc": ""})
    assert r.status_code == 200
    tz = logic.get_settings().timezone
    assert r.json()["message"] == f"Saved. Reminders go out on weekdays from 09:00 ({tz}), so the next ones will be sent then."
    assert r.json()["snapshot"]["reminderSendHour"] == 9
