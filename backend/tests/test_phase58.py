"""v3 Phase-58：登记本人在 Pending 时可以换案例的演示文件（传新版、删旧版）。

用户 2026-12-15："现在需要把更新PPT也放开"。与 Edit Registration（Phase-57）同一套：登记本人、Manager、Sourcing admin；
登记本人只在 Pending、只在最近一次登场；Final PPT 仍只有经理 / 管理员（不在这里放开）。
"""

import pytest

from app.config import get_settings
from tests.test_api import _edit_payload
from tests.test_files import _admin, _upload
from tests.test_phase31 import _confirmed_case
from tests.test_phase57 import ANON, _other_user


@pytest.fixture(autouse=True)
def _upload_dir(tmp_path, monkeypatch):
    monkeypatch.setattr(get_settings(), "upload_dir", str(tmp_path / "uploads"))


async def test_the_submitter_replaces_the_presentation_of_a_pending_case(async_client):
    admin = await _admin(async_client)
    case = await _confirmed_case(async_client, admin, 58001)
    url = f"/api/cases/{case['id']}/files"
    old = (await _upload(async_client, url, "deck v1.pptx", b"v1", admin)).json()["file"]

    # 默认登录的就是提交人：传新版、删旧版
    r = await _upload(async_client, url, "deck v2.pptx", b"v2", {})
    assert r.status_code == 200, r.text
    new = r.json()["file"]
    assert new["uploadedBy"] == "Test User" and new["originalName"] == "deck v2.pptx"
    r = await async_client.delete(f"{url}/{old['id']}")
    assert r.status_code == 200, r.text
    assert [f["id"] for f in r.json()["case"]["files"]] == [new["id"]]
    assert (await async_client.get(f"/api/files/{old['id']}")).status_code == 404
    assert (await async_client.get(f"/api/files/{new['id']}")).status_code == 200
    stored = next(c for c in r.json()["snapshot"]["cases"] if c["id"] == case["id"])
    assert stored["meetingDecision"] == "PENDING"  # 换文件不碰别的


async def test_other_users_and_anonymous_cannot_change_the_files(async_client):
    admin = await _admin(async_client)
    case = await _confirmed_case(async_client, admin, 58002)
    url = f"/api/cases/{case['id']}/files"
    rec = (await _upload(async_client, url, "deck.pptx", b"d", admin)).json()["file"]
    other = await _other_user(async_client)

    r = await _upload(async_client, url, "mine.pptx", b"x", other)
    assert r.status_code == 403 and "person who registered this case" in r.json()["detail"]
    r = await async_client.delete(f"{url}/{rec['id']}", headers=other)
    assert r.status_code == 403
    assert (await _upload(async_client, url, "x.pptx", b"x", ANON)).status_code == 401
    assert (await async_client.delete(f"{url}/{rec['id']}", headers=ANON)).status_code == 401
    assert (await _upload(async_client, "/api/cases/NOPE/files", "x.pptx", b"x", admin)).status_code == 404
    assert (await async_client.delete(f"{url}/F-missing")).status_code == 404
    snap = (await async_client.get("/api/bootstrap")).json()
    assert [f["id"] for f in next(c for c in snap["cases"] if c["id"] == case["id"])["files"]] == [rec["id"]]


async def test_decided_cases_keep_their_files_for_the_submitter_but_not_for_managers(async_client):
    admin = await _admin(async_client)
    case = await _confirmed_case(async_client, admin, 58003)  # €200 → Level 4，记 Approved 不要演示文稿（Phase-39）
    url = f"/api/cases/{case['id']}/files"
    rec = (await _upload(async_client, url, "deck.pptx", b"d", admin)).json()["file"]
    r = await async_client.put(f"/api/cases/{case['id']}", headers=admin, json=_edit_payload(case, meetingDecision="APPROVED"))
    assert r.status_code == 200, r.text

    r = await _upload(async_client, url, "late.pptx", b"x", {})
    assert r.status_code == 403
    assert r.json()["detail"] == ("The presentation files can only be changed while the case is Pending — "
                                  "ask a Manager or the Sourcing admin.")
    assert (await async_client.delete(f"{url}/{rec['id']}")).status_code == 403
    # 经理 / 管理员照旧随时可以
    assert (await _upload(async_client, url, "final.pptx", b"x", admin)).status_code == 200
    assert (await async_client.delete(f"{url}/{rec['id']}", headers=admin)).status_code == 200
