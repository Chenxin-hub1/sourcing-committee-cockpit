"""v3 Phase-53：拆分案例 —— 勾选的零件号拆成同一周的新案例，编号原号加后缀，Pending。

领导 2026-11-23："a case have 8 PNs, 2 belongs to NA, and 6 belongs to EU. We can approve EU case with certain
follow up actions and leave 2 NA ones pending for a further update and decision"。用户定：拆出的用原号加后缀。
"""

from __future__ import annotations

import pytest

from app import logic
from tests.test_api import VALID_SUBMISSION, _edit_payload, _get_case
from tests.test_feedback import TASK

PARTS = [
    {**VALID_SUBMISSION["partNumbers"][0], "partNumber": f"R00{i}", "partDescription": f"Switch {i}",
     "recommendedSupplier": "ODW" if i < 3 else "NA Supplier"}
    for i in range(1, 5)
]


def _login(client, email, password):
    r = client.post("/api/auth/login", json={"email": email, "password": password})
    assert r.status_code == 200, r.text
    return {"X-Session-Token": r.json()["token"]}


@pytest.fixture
def admin(api_client):
    return _login(api_client, "admin@zf.com", "test-admin")


@pytest.fixture
def bundle(api_client, admin):
    """4 个零件号的登记，确认成案例后记上决议与一条待办。"""
    body = {**VALID_SUBMISSION, "partNumbers": PARTS, "peakYearSpend": 1_000_000, "lifetimeSpend": 4_000_000,
            "region": ["EU", "NA"], "bpgAvailable": "Yes"}
    r = api_client.post("/api/submissions", json=body)
    assert r.status_code == 200, r.text
    r = api_client.post(f"/api/submissions/{r.json()['subId']}/confirm", headers=admin)
    assert r.status_code == 200, r.text
    return r.json()["case"]


def _split(client, headers, row_id, **over):
    body = {"partIndexes": [2, 3], "region": ["NA"], "peakYearSpend": 250_000, "lifetimeSpend": 1_000_000,
            "remainingPeakYearSpend": 750_000, "remainingLifetimeSpend": 3_000_000, **over}
    return client.post(f"/api/cases/{row_id}/split", json=body, headers=headers)


def test_split_moves_the_ticked_part_numbers_into_a_pending_case_with_a_suffix(api_client, admin, bundle):
    r = _split(api_client, admin, bundle["id"])
    assert r.status_code == 200, r.text
    new = r.json()["case"]
    assert new["swatId"] == bundle["swatId"] + "-2"
    assert [p["partNumber"] for p in new["partNumbers"]] == ["R003", "R004"]
    assert (new["meetingDecision"], new["region"], new["followUps"], new["files"]) == ("PENDING", "NA", [], [])
    assert (new["weekNum"], new["meetingYear"]) == (bundle["weekNum"], bundle["meetingYear"])
    assert new["caseNumber"] == bundle["caseNumber"] + 1
    assert (new["peakYearSpend"], new["lifetimeSpend"], new["decisionLevel"]) == (250_000, 1_000_000, "Level 3")
    assert new["recommendedSupplier"] == "NA Supplier"
    assert new["splitFrom"]["swatId"] == bundle["swatId"] and new["splitFrom"]["caseId"] == bundle["id"]
    assert new["committeeDiscussion"].startswith(f"Split from {bundle['swatId']} (")
    orig = _get_case(api_client, bundle["id"])
    assert [p["partNumber"] for p in orig["partNumbers"]] == ["R001", "R002"]
    assert (orig["peakYearSpend"], orig["lifetimeSpend"], orig["decisionLevel"]) == (750_000, 3_000_000, "Level 2")
    assert orig["recommendedSupplier"] == "ODW" and orig["region"] == "EU + NA"
    assert orig["splitInto"] == [{"swatId": new["swatId"], "caseId": new["id"], "count": 2, "when": orig["splitInto"][0]["when"]}]
    # 再拆一次：后缀往后排
    r = _split(api_client, admin, bundle["id"], partIndexes=[1], remainingPeakYearSpend=500_000)
    assert r.status_code == 200, r.text
    assert r.json()["case"]["swatId"] == bundle["swatId"] + "-3"
    assert r.json()["case"]["partNumbers"] is None and r.json()["case"]["partNumber"] == "R002"
    assert _get_case(api_client, bundle["id"])["partNumbers"] is None  # 只剩一个零件号


def test_follow_ups_and_files_stay_on_the_original(api_client, admin, bundle):
    case = _get_case(api_client, bundle["id"])
    r = api_client.put(f"/api/cases/{case['id']}", headers=admin, json=_edit_payload(
        case, followUps=[dict(TASK)], partNumbers=PARTS, peakYearSpend=1_000_000, lifetimeSpend=4_000_000))
    assert r.status_code == 200, r.text
    new = _split(api_client, admin, bundle["id"]).json()["case"]
    assert new["followUps"] == []
    assert [t["id"] for t in _get_case(api_client, bundle["id"])["followUps"]] == ["FU-FB1"]


def test_split_rules(api_client, admin, bundle):
    anon = {"X-Session-Token": ""}
    assert _split(api_client, anon, bundle["id"]).status_code == 401
    assert _split(api_client, admin, "C-NOPE").status_code == 404
    for over, msg in (({"partIndexes": []}, "Tick the part numbers"),
                      ({"partIndexes": [0, 1, 2, 3]}, "Leave at least one part number"),
                      ({"partIndexes": [9]}, "Tick the part numbers"),
                      ({"region": []}, "Select at least one Region"),
                      ({"lifetimeSpend": 0}, "of the part numbers you move"),
                      ({"remainingPeakYearSpend": None}, "stay with this case")):
        r = _split(api_client, admin, bundle["id"], **over)
        assert r.status_code == 422 and msg in r.json()["detail"], (over, r.text)
    assert _get_case(api_client, bundle["id"]).get("splitInto") is None  # 被拦下时什么都没动


def test_only_the_latest_appearance_with_two_part_numbers_can_be_split():
    one = {"id": "C1", "swatId": "S", "weekNum": 40, "meetingYear": 2026, "partNumbers": None}
    assert "two or more part numbers" in logic.split_problems(one, [one], {"partIndexes": [0]})[0]
    old = {"id": "C1", "swatId": "S", "weekNum": 40, "meetingYear": 2026, "partNumbers": [{}, {}]}
    later = {"id": "C2", "swatId": "S", "weekNum": 44, "meetingYear": 2026, "partNumbers": [{}, {}]}
    body = {"partIndexes": [1], "region": "NA", "peakYearSpend": 1, "lifetimeSpend": 1,
            "remainingPeakYearSpend": 1, "remainingLifetimeSpend": 1}
    assert logic.split_problems(old, [old, later], body) == ["Only the latest meeting record of a case can be split."]
    assert logic.split_problems(later, [old, later], body) == []
    assert logic.next_split_id("S", [old, {"swatId": "S-2"}], [{"caseId": "S-3"}]) == "S-4"


# ---------- 审查后补的（2026-11-23） ----------


def test_a_stale_split_panel_is_refused_instead_of_moving_the_wrong_rows(api_client, admin, bundle):
    seen = [p["partNumber"] for p in PARTS]
    assert _split(api_client, admin, bundle["id"], partIndexes=[0], expectedPartNumbers=seen,
                  remainingPeakYearSpend=900_000).status_code == 200      # 经理 B 先拆走 R001
    r = _split(api_client, admin, bundle["id"], partIndexes=[2], expectedPartNumbers=seen)  # 经理 A 的面板还是 4 行
    assert r.status_code == 422 and "has changed since you opened Split case" in r.json()["detail"]
    assert [p["partNumber"] for p in _get_case(api_client, bundle["id"])["partNumbers"]] == ["R002", "R003", "R004"]


def test_split_links_use_real_ids_and_deleting_the_split_cleans_the_link(api_client, admin, bundle):
    seeded = api_client.get("/api/bootstrap").json()["cases"][0]["swatId"]
    assert api_client.delete(f"/api/cases/{seeded}", headers=admin).status_code == 200  # 行号上限往后跳
    new = _split(api_client, admin, bundle["id"]).json()["case"]
    orig = _get_case(api_client, bundle["id"])
    assert orig["splitInto"][0]["caseId"] == new["id"]
    assert new["id"] in {c["id"] for c in api_client.get("/api/bootstrap").json()["cases"]}
    assert api_client.delete(f"/api/cases/{new['swatId']}", headers=admin).status_code == 200
    assert "splitInto" not in _get_case(api_client, bundle["id"])


def test_same_week_tie_picks_the_same_latest_record_as_the_page():
    a = {"id": "C1", "swatId": "S", "weekNum": 40, "meetingYear": 2026, "caseNumber": 1, "partNumbers": [{}, {}]}
    b = {"id": "C2", "swatId": "S", "weekNum": 40, "meetingYear": 2026, "caseNumber": 4, "partNumbers": [{}, {}]}
    assert logic.latest_appearance(b, [a, b]) and not logic.latest_appearance(a, [a, b])
    c = {**b, "id": "C3"}  # 完全并列：存储顺序里后面那条（页面排序同样稳定）
    assert logic.latest_appearance(c, [a, b, c]) and not logic.latest_appearance(b, [a, b, c])


def test_the_split_case_drops_excel_decision_text_and_keeps_the_registration(api_client, admin, bundle):
    case = {**_get_case(api_client, bundle["id"]), "decisionText": "Approved with conditions", "sourcingId": "X"}
    rows = [{**p, "sourcingId": f"1100000{i}"} for i, p in enumerate(case["partNumbers"])]
    case["partNumbers"] = rows
    cases = [case]
    new = logic.split_case(case, cases, [], {"partIndexes": [1, 2, 3], "region": "NA", "peakYearSpend": 1, "lifetimeSpend": 1,
                                             "remainingPeakYearSpend": 1, "remainingLifetimeSpend": 1})
    assert "decisionText" not in new and "sourcingId" not in new
    assert case["partNumbers"] is None and case["sourcingId"] == "11000000"  # 只剩一行：行上的 SWAT 号放到顶层
    # 拆出来的案例沿用原案例的登记单：登记人能改它的 Case Comments
    sub = {"status": "Registration Confirmed", "approvedSwatId": case["swatId"], "submittedAt": case["createdDate"],
           "submitterEmail": "t.ester@zf.com"}
    new["splitFrom"]["caseId"] = case["id"]
    assert logic.is_case_submitter(new, [sub], "t.ester@zf.com", [case, new])
    assert not logic.is_case_submitter(new, [sub], "t.ester@zf.com")  # 不给案例列表就找不到原案例
