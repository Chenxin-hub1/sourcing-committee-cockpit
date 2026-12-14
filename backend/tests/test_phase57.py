"""v3 Phase-57：登记本人（及经理 / 管理员）改 Pending 案例的登记信息（供应商、价格、摊销……），不改决议。

领导 2026-12-14："不是让他们改 sourcing 状态，只改 registeration 信息"；用户同日定：登记本人、Manager、admin 可改，
只在 Pending 时、只改最近的一次登场；决议、会议讨论、待办、链接、改周、手选级别不开放。
"""

from app import logic
from tests.test_api import _edit_payload
from tests.test_files import _admin
from tests.test_phase31 import _confirmed_case

ANON = {"X-Session-Token": ""}


def _registration(case, **over):
    """登记信息编辑的请求体：和页面一样带全部登记字段。"""
    p = {
        "partNumbers": [{"partNumber": case["partNumber"], "partDescription": case["partDescription"],
                         "project": case["project"], "sourcingType": case["sourcingType"],
                         "recommendedSupplier": case["recommendedSupplier"],
                         "pcPriceCQA": "1.25", "supplierPriceLanded": "1.1", "toolingCQA": "120000", "supplierToolingCost": "118500"}],
        "peakYearSpend": case["peakYearSpend"], "lifetimeSpend": case["lifetimeSpend"],
        "region": case["region"], "family": case["family"], "cluster": case["cluster"],
        "parentPF": case.get("parentPF", ""), "partFamilyCode": case.get("partFamilyCode", ""), "presenter": case["presenter"],
        "toolingPayment": "Lumpsum", "fraAvailable": "Yes",
    }
    p.update(over)
    return p


async def _other_user(client):
    r = await client.post("/api/auth/register", json={"email": "other@zf.com", "name": "Other", "password": "other-pass-1"})
    return {"X-Session-Token": r.json()["token"]}


async def _with_task(client, admin, case):
    """经理在 Edit Case 里给 Pending 案例加一条待办、写一段讨论（Phase-41 起 Pending 也能有待办）。"""
    task = {"id": "FU-57", "task": "Check amortization plan", "responsible": "Anna", "dueDate": "2027-01-15",
            "status": "Open", "notifyEmail": "anna@zf.com", "channel": "Email"}
    r = await client.put(f"/api/cases/{case['id']}", headers=admin,
                         json=_edit_payload(case, committeeDiscussion="Discussed once", followUps=[task]))
    assert r.status_code == 200, r.text
    return r.json()["case"]


async def test_the_submitter_changes_supplier_price_and_amortization(async_client):
    admin = await _admin(async_client)
    case = await _with_task(async_client, admin, await _confirmed_case(async_client, admin, 57001))
    assert (await async_client.get(f"/api/cases/{case['id']}/registration/access")).json() == {"canEdit": True}

    body = _registration(case, amortizationTotal="36000", amortizationPcs=120000, peakYearSpend=400_000, lifetimeSpend=1_600_000)
    body["partNumbers"][0].update(recommendedSupplier="New Supplier Ltd.", supplierPriceLanded="1.05")
    # 页面之外硬塞进来的决议、讨论、待办、链接、级别、改周一律不认
    body.update(meetingDecision="APPROVED", committeeDiscussion="hacked", followUps=[], decisionLevel="Level 4",
                sourcingPresentationLink="https://example.com/x", finalDocLink="https://example.com/y",
                meetingDate="2027-03-03", commodity="Webbing")
    r = await async_client.put(f"/api/cases/{case['id']}/registration", json=body)  # 默认登录的就是提交人
    assert r.status_code == 200, r.text
    saved = r.json()["case"]
    assert saved["recommendedSupplier"] == "New Supplier Ltd."
    assert saved["supplierPriceLanded"] == "1.05"
    assert saved["amortizationTotal"] == "36000" and saved["amortizationPcs"] == 120000
    assert saved["amortizationPerPc"] == logic.amortization_per_pc("36000", 120000)
    assert (saved["peakYearSpend"], saved["lifetimeSpend"]) == (400_000, 1_600_000)
    assert saved["decisionLevel"] == "Level 2"  # 级别按改过的 Lifetime Spend 重算（Phase-45），不认请求里的
    assert saved["meetingDecision"] == "PENDING"
    assert saved["committeeDiscussion"] == "Discussed once"
    assert [t["id"] for t in saved["followUps"]] == ["FU-57"] and saved["followUps"][0]["notifyEmail"] == "anna@zf.com"
    assert saved["sourcingPresentationLink"] == "" and saved["finalDocLink"] == ""
    assert (saved["weekNum"], saved["meetingDateISO"]) == (case["weekNum"], case["meetingDateISO"])
    assert saved["commodity"] == case.get("commodity")
    stored = next(c for c in r.json()["snapshot"]["cases"] if c["id"] == case["id"])
    assert stored["recommendedSupplier"] == "New Supplier Ltd."


async def test_only_the_submitter_managers_and_admin_may_edit(async_client):
    admin = await _admin(async_client)
    case = await _confirmed_case(async_client, admin, 57002)
    url, access = f"/api/cases/{case['id']}/registration", f"/api/cases/{case['id']}/registration/access"
    other = await _other_user(async_client)

    r = await async_client.put(url, json=_registration(case, presenter="Other"), headers=other)
    assert r.status_code == 403
    assert "person who registered this case" in r.json()["detail"]
    assert (await async_client.put(url, json=_registration(case), headers=ANON)).status_code == 401
    assert (await async_client.get(access, headers=other)).json() == {"canEdit": False}
    assert (await async_client.get(access, headers=ANON)).json() == {"canEdit": False}
    assert (await async_client.get(access, headers=admin)).json() == {"canEdit": True}
    assert (await async_client.get("/api/cases/NOPE/registration/access")).status_code == 404
    assert (await async_client.put("/api/cases/NOPE/registration", json=_registration(case), headers=admin)).status_code == 404

    r = await async_client.put(url, json=_registration(case, presenter="Set by admin"), headers=admin)
    assert r.status_code == 200, r.text
    assert r.json()["case"]["presenter"] == "Set by admin"


async def test_decided_cases_are_locked(async_client):
    admin = await _admin(async_client)
    case = await _confirmed_case(async_client, admin, 57003)  # €200 → Level 4，记 Approved 不要演示文稿（Phase-39）
    r = await async_client.put(f"/api/cases/{case['id']}", headers=admin, json=_edit_payload(case, meetingDecision="APPROVED"))
    assert r.status_code == 200, r.text
    case = r.json()["case"]

    assert (await async_client.get(f"/api/cases/{case['id']}/registration/access")).json() == {"canEdit": False}
    for headers in ({}, admin):  # 提交人和管理员都一样：定下来的走 Edit Case
        r = await async_client.put(f"/api/cases/{case['id']}/registration", json=_registration(case, presenter="x"), headers=headers)
        assert r.status_code == 403
        assert "only be changed while the case is Pending" in r.json()["detail"]


async def test_problems_are_listed_and_nothing_is_saved(async_client):
    admin = await _admin(async_client)
    case = await _confirmed_case(async_client, admin, 57004)
    body = _registration(case, region="", lifetimeSpend=3_500_000, bpgAvailable="No", belowCQA="No", cqaJustification="")
    r = await async_client.put(f"/api/cases/{case['id']}/registration", json=body)
    assert r.status_code == 422
    detail = r.json()["detail"]
    assert "Select at least one Region." in detail
    assert "requires an available BPG" in detail
    assert "justification" in detail
    snap = (await async_client.get("/api/bootstrap")).json()
    stored = next(c for c in snap["cases"] if c["id"] == case["id"])
    assert (stored["region"], stored["lifetimeSpend"]) == (case["region"], case["lifetimeSpend"])

    # 至少一个零件号，且零件号与描述都要填
    r = await async_client.put(f"/api/cases/{case['id']}/registration", json=_registration(case, partNumbers=[]))
    assert r.status_code == 422


def test_only_the_latest_pending_appearance_is_open():
    older = {"id": "A", "swatId": "S1", "weekNum": 40, "meetingYear": 2026, "caseNumber": 1, "meetingDecision": "PENDING"}
    newer = {"id": "B", "swatId": "S1", "weekNum": 44, "meetingYear": 2026, "caseNumber": 2, "meetingDecision": "PENDING"}
    cases = [older, newer]
    assert logic.registration_edit_block(newer, cases) is None
    assert "latest meeting record" in (logic.registration_edit_block(older, cases) or "")
    newer["meetingDecision"] = "CONDITIONAL APPROVAL"
    assert "while the case is Pending" in (logic.registration_edit_block(newer, cases) or "")


async def test_the_registration_rules_still_apply_after_an_edit(async_client):
    """审查发现：编辑页的商务门槛只拦"明确答 No"，buyer 能把必填的价格、Tooling Payment 清空、金额改成 0 存下来。"""
    admin = await _admin(async_client)
    case = await _confirmed_case(async_client, admin, 57005)
    url = f"/api/cases/{case['id']}/registration"

    body = _registration(case, toolingPayment="", peakYearSpend=0, lifetimeSpend=0)
    body["partNumbers"][0].update(pcPriceCQA=None, supplierPriceLanded=None)
    r = await async_client.put(url, json=body)
    assert r.status_code == 422
    detail = r.json()["detail"]
    assert "Peak Year Spend and Lifetime Spend" in detail
    assert "Pc Price CQA, Supplier Price (landed)" in detail
    assert "Tooling Payment" in detail
    stored = next(c for c in (await async_client.get("/api/bootstrap")).json()["cases"] if c["id"] == case["id"])
    assert (stored["lifetimeSpend"], stored["toolingPayment"]) == (case["lifetimeSpend"], "Lumpsum")

    # 改到 Level 2 却没答 FRA、超过 3 Mio 没答 BPG：同提交页一样要答（编辑页留空放行，这里不行）
    r = await async_client.put(url, json=_registration(case, lifetimeSpend=3_500_000, fraAvailable="", bpgAvailable=""))
    assert r.status_code == 422
    assert "FRA" in r.json()["detail"] and "BPG" in r.json()["detail"]
    # 各项都在就能存，且每个问题只说一次（不和编辑页的门槛重复）
    r = await async_client.put(url, json=_registration(case, lifetimeSpend=3_500_000, bpgAvailable="No", belowCQA="No"))
    assert r.status_code == 422
    assert r.json()["detail"].count("BPG") == 1 and r.json()["detail"].count("justification") == 1


async def test_a_long_presenter_set_by_a_manager_does_not_block_the_submitter(async_client):
    admin = await _admin(async_client)
    case = await _confirmed_case(async_client, admin, 57006)
    r = await async_client.put(f"/api/cases/{case['id']}", headers=admin, json=_edit_payload(case, presenter="P" * 120))
    assert r.status_code == 200, r.text
    case = r.json()["case"]
    r = await async_client.put(f"/api/cases/{case['id']}/registration", json=_registration(case, amortizationTotal="1000", amortizationPcs=10))
    assert r.status_code == 200, r.text
    assert r.json()["case"]["presenter"] == "P" * 120


async def test_row_fields_and_cluster_follow_the_registration_page(async_client):
    """审查发现：行上清空的供应商 / 项目 / 类型被补成案例汇总值（"A, B"）存下；Cluster 能存任意文字。"""
    admin = await _admin(async_client)
    case = await _confirmed_case(async_client, admin, 57007)
    url = f"/api/cases/{case['id']}/registration"
    body = _registration(case)
    body["partNumbers"].append({**body["partNumbers"][0], "partNumber": "2", "recommendedSupplier": "Second Supplier"})
    r = await async_client.put(url, json=body)
    assert r.status_code == 200, r.text
    case = r.json()["case"]

    body = _registration(case, partNumbers=[{**row, "recommendedSupplier": "", "project": ""} if i else row
                                            for i, row in enumerate(body["partNumbers"])])
    r = await async_client.put(url, json=body)
    assert r.status_code == 422
    assert "Project, Sourcing Type and Recommended Supplier for every part number row" in r.json()["detail"]

    ok = _registration(case, partNumbers=body["partNumbers"][:1])
    r = await async_client.put(url, json={**ok, "cluster": "Totally Bogus"})
    assert r.status_code == 422 and "Choose the Cluster from the list." in r.json()["detail"]
    r = await async_client.put(url, json={**ok, "cluster": "Chemical"})
    assert r.status_code == 200, r.text
    assert r.json()["case"]["cluster"] == "Chemical"
