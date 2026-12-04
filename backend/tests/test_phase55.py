"""v3 Phase-55：Committee Discussion 不再预填 "Pending for Sourcing Committee Review"。

新登记确认的案例留空；启动时一次性清掉旧数据里恰好是这句占位句的，人写过的内容不动。
"""

from __future__ import annotations

from app import logic, service
from tests.test_files import _admin, _submit


async def test_confirmed_registration_starts_with_empty_committee_discussion(async_client):
    admin = await _admin(async_client)
    sub_id, _ = await _submit(async_client, 40355)
    r = await async_client.post(f"/api/submissions/{sub_id}/confirm", headers=admin)
    assert r.status_code == 200, r.text
    case = r.json()["case"]
    assert case["meetingDecision"] == "PENDING"
    assert case["committeeDiscussion"] == ""


async def test_startup_clears_the_legacy_placeholder_once(isolated_app):
    from app import db

    async with db.SessionLocal() as session:
        await service.init_db(session)
        texts = {
            "P1": "Pending for Sourcing Committee Review",
            "P2": "  Pending for Sourcing Committee Review \n",  # 前后空白不算
            "W1": "Pending for Sourcing Committee Review\n1. Check capacity -- Rafal",  # 人在后面写了东西：不动
            "W2": "Approved. No open points.",
        }
        cases: list[dict] = []
        for n, (swat, text) in enumerate(texts.items(), start=1):
            cases.append(logic.mk_case({"swatId": swat, "weekNum": 44, "caseNumber": n, "meetingYear": 2026,
                                        "committeeDiscussion": text}, cases))
        await service.insert_cases(session, cases)
        await service._set_kv(session, service.PENDING_DISCUSSION_KEY, None)
        await session.commit()

        await service._clear_pending_discussion(session)
        await session.commit()
        got = {c["swatId"]: c["committeeDiscussion"] for c in (await service.load_state(session))["cases"]}
        assert (got["P1"], got["P2"]) == ("", "")
        assert (got["W1"], got["W2"]) == (texts["W1"], texts["W2"])
        assert (await service._kv_doc(session, service.PENDING_DISCUSSION_KEY)) == {"cleared": True}

        # 只跑一次：之后有人自己写下这句话，重启不会再清
        p1 = next(c for c in (await service.load_state(session))["cases"] if c["swatId"] == "P1")
        p1["committeeDiscussion"] = logic.LEGACY_PENDING_DISCUSSION
        await service.upsert_case(session, p1)
        await session.commit()
        await service._clear_pending_discussion(session)
        await session.commit()
        p1 = next(c for c in (await service.load_state(session))["cases"] if c["swatId"] == "P1")
        assert p1["committeeDiscussion"] == logic.LEGACY_PENDING_DISCUSSION
