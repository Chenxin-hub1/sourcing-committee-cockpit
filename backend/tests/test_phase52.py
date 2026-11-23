"""v3 Phase-52：Bring back to review —— 同一 SWAT 号再次登记确认后，之前没关的待办转到新的一次登场。

领导 2026-11-23："and we can keep the follow up actions, not lost"。登记页预填在前端（frontend-regression.mjs）。
"""

from __future__ import annotations

import pytest

from app import logic
from tests.test_api import VALID_SUBMISSION, _edit_payload, _get_case
from tests.test_feedback import TASK, TASK2, _decided_case, _task


def _login(client, email, password):
    r = client.post("/api/auth/login", json={"email": email, "password": password})
    assert r.status_code == 200, r.text
    return {"X-Session-Token": r.json()["token"]}


@pytest.fixture
def admin(api_client):
    return _login(api_client, "admin@zf.com", "test-admin")


def _bring_back(client, admin, sub_id="SUB-0003"):
    """同一个案例号再登记一次并确认（Bring back 按钮预填后提交的就是这样一份登记）。"""
    r = client.post("/api/submissions", json=VALID_SUBMISSION)
    assert r.status_code == 200, r.text
    assert r.json()["subId"] == sub_id
    r = client.post(f"/api/submissions/{sub_id}/confirm", headers=admin)
    assert r.status_code == 200, r.text
    return r.json()["case"]


def test_open_follow_ups_move_to_the_new_appearance_and_closed_ones_stay(api_client, admin):
    done = {**TASK2, "id": "FU-DONE", "status": "Closed"}
    old = _decided_case(api_client, admin, [TASK, done], finalDocLink="https://zf.sharepoint.com/f.pptx")
    new = _bring_back(api_client, admin)
    assert new["swatId"] == old["swatId"] and new["id"] != old["id"]
    assert new["meetingDecision"] == "PENDING"
    assert [t["id"] for t in new["followUps"]] == ["FU-FB1"]
    moved = new["followUps"][0]
    assert moved["carriedFrom"] == {"caseId": old["id"], "week": logic.week_label(old)}
    assert (moved["notifyEmail"], moved["dueDate"], new["actionStatus"]) == ("sp.abc@zf.com", "2027-02-18", "Open")
    before = _get_case(api_client, old["id"])
    assert [t["id"] for t in before["followUps"]] == ["FU-DONE"]
    assert before["actionStatus"] == "Closed"
    [note] = before["followUpsMoved"]
    assert (note["toCaseId"], note["week"], note["count"]) == (new["id"], logic.week_label(new), 1)
    # 待办接口照常找得到它（现在在新的一次登场里）
    c, t = _task(api_client, "FU-FB1")
    assert c["id"] == new["id"] and t["task"] == TASK["task"]


def test_old_appearance_can_still_be_edited_without_a_final_document(api_client, admin):
    """转走待办后旧的一次只剩已关闭的：结案在新的一次，旧的保存不被规则 2（要 Final PPT）拦住。"""
    done = {**TASK2, "id": "FU-DONE", "status": "Closed"}
    old = _decided_case(api_client, admin, [TASK, done], finalDocLink="https://zf.sharepoint.com/f.pptx")
    # 去掉链接后（旧数据常见没有最终文件），只剩已关闭的待办
    _bring_back(api_client, admin)
    before = _get_case(api_client, old["id"])
    r = api_client.put(f"/api/cases/{old['id']}", headers=admin,
                       json=_edit_payload(before, finalDocLink="", committeeDiscussion="Came back in a later week"))
    assert r.status_code == 200, r.text
    assert logic.has_final_files({"followUpsMoved": [{"count": 1}]}) is True
    assert logic.has_final_files({}) is False


def test_editing_the_new_appearance_keeps_where_a_task_came_from(api_client, admin):
    old = _decided_case(api_client, admin, [TASK])
    new = _bring_back(api_client, admin)
    edited = [{**new["followUps"][0], "notes": "price updated", "carriedFrom": {"caseId": "forged", "week": "x"}}]
    r = api_client.put(f"/api/cases/{new['id']}", headers=admin, json=_edit_payload(new, followUps=edited))
    assert r.status_code == 200, r.text
    t = _get_case(api_client, new["id"])["followUps"][0]
    assert t["notes"] == "price updated"
    assert t["carriedFrom"]["caseId"] == old["id"]  # 以库里为准，浏览器带来的不算


def test_a_first_registration_or_another_case_moves_nothing():
    a1 = {"id": "C1", "swatId": "SWAT-1", "weekNum": 40, "meetingYear": 2026, "followUps": [dict(TASK)]}
    other = {"id": "C2", "swatId": "SWAT-2", "weekNum": 41, "meetingYear": 2026, "followUps": [dict(TASK2)]}
    new = {"id": "C3", "swatId": "SWAT-3", "weekNum": 48, "meetingYear": 2026, "followUps": []}
    assert logic.carry_open_follow_ups(new, [a1, other]) == []
    assert new["followUps"] == [] and "actionStatus" not in new
    # 两次以前的登场都还有没关的：都转过来，各记各的来源
    a2 = {"id": "C4", "swatId": "SWAT-1", "weekNum": 44, "meetingYear": 2026,
          "followUps": [{**TASK2, "status": "Overdue"}]}
    back = {"id": "C5", "swatId": "SWAT-1", "weekNum": 48, "meetingYear": 2026, "followUps": []}
    changed = logic.carry_open_follow_ups(back, [a1, a2, other])
    assert [c["id"] for c in changed] == ["C1", "C4"]
    assert [t["carriedFrom"]["week"] for t in back["followUps"]] == ["2026-KW40", "2026-KW44"]
    assert back["actionStatus"] == "Overdue"
    assert (a1["followUps"], a1["actionStatus"], a2["actionStatus"]) == ([], None, None)
    assert other["followUps"][0]["id"] == "FU-FB2"


# ---------- 审查后补的（2026-11-23） ----------


def test_the_final_document_exemption_covers_only_tasks_kept_at_the_move(api_client, admin):
    """旧的一次之后又加了新待办、关掉：照样要最终文件（豁免只管转走那一刻剩下的已关闭待办）。"""
    done = {**TASK2, "id": "FU-DONE", "status": "Closed"}
    old = _decided_case(api_client, admin, [TASK, done], finalDocLink="https://zf.sharepoint.com/f.pptx")
    _bring_back(api_client, admin)
    before = _get_case(api_client, old["id"])
    assert before["followUpsMoved"][0]["keptTaskIds"] == ["FU-DONE"]
    late = {**TASK, "id": "FU-NEW3", "status": "Closed", "task": "Added later"}
    r = api_client.put(f"/api/cases/{old['id']}", headers=admin,
                       json=_edit_payload(before, finalDocLink="", followUps=[*before["followUps"], late]))
    assert r.status_code == 422 and "Final PPT" in r.json()["detail"]
    assert logic.follow_ups_moved_on({"followUpsMoved": [{"keptTaskIds": ["A"]}], "followUps": [{"id": "A"}]})
    assert not logic.follow_ups_moved_on({"followUpsMoved": [{"keptTaskIds": ["A"]}], "followUps": [{"id": "A"}, {"id": "B"}]})


def test_only_earlier_appearances_give_up_their_tasks():
    later = {"id": "C1", "swatId": "S", "weekNum": 50, "meetingYear": 2026, "caseNumber": 1, "followUps": [dict(TASK)]}
    earlier_new = {"id": "C2", "swatId": "S", "weekNum": 48, "meetingYear": 2026, "caseNumber": 3, "followUps": []}
    assert logic.carry_open_follow_ups(earlier_new, [later]) == []
    assert later["followUps"][0]["id"] == "FU-FB1"


def test_a_stale_edit_form_of_the_old_appearance_says_where_the_task_went(api_client, admin):
    old = _decided_case(api_client, admin, [TASK])
    stale = _get_case(api_client, old["id"])          # 这页在再次上会之前就打开了
    new = _bring_back(api_client, admin)
    r = api_client.put(f"/api/cases/{old['id']}", headers=admin, json=_edit_payload(stale, committeeDiscussion="typo fix"))
    assert r.status_code == 422
    assert f"FU-FB1 has moved to the {logic.week_label(new)} meeting record" in r.json()["detail"]


def test_links_use_the_real_row_id_even_after_a_deletion(api_client, admin):
    """删过案例后新行号会往后跳：转出记录里的 toCaseId 必须是真实落库的那条。"""
    seeded = api_client.get("/api/bootstrap").json()["cases"][0]["swatId"]
    assert api_client.delete(f"/api/cases/{seeded}", headers=admin).status_code == 200  # 删一条示例案例，行号上限往后跳
    r = api_client.post("/api/submissions", json=VALID_SUBMISSION)
    assert r.status_code == 200
    first = api_client.post(f"/api/submissions/{r.json()['subId']}/confirm", headers=admin).json()["case"]
    edit = _edit_payload(first, meetingDecision="APPROVED", sourcingPresentationLink="https://zf.sharepoint.com/p.pptx", followUps=[TASK])
    assert api_client.put(f"/api/cases/{first['id']}", headers=admin, json=edit).status_code == 200
    r = api_client.post("/api/submissions", json=VALID_SUBMISSION)
    new = api_client.post(f"/api/submissions/{r.json()['subId']}/confirm", headers=admin).json()["case"]
    ids = {c["id"] for c in api_client.get("/api/bootstrap").json()["cases"]}
    moved = _get_case(api_client, first["id"])["followUpsMoved"][0]
    assert moved["toCaseId"] == new["id"] and new["id"] in ids
