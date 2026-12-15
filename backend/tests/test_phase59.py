"""v3 Phase-59：待办进展邮件按地区 / Family case 发给负责的经理，不再发给全部经理。

领导 2026-12-15："follow up actions 能不能不带上所有的manager……NA相关的才抄送William Shorter，AP相关的才抄送 Eric Wu，
family case 才抄送 Phil Chen"。用户同日定"先按照给的信息做"：Accounts 页给经理 / 管理员账号勾负责范围（AP / EU / NA /
CLS / Family / All），按案例 Region 与登记单 Family Case 匹配；没人对上时发给 Sourcing admin；谁能批准不变。
"""

from app import logic

# admin / sent 是 test_feedback 里的 fixture，导进来给本文件的测试用
from tests.test_feedback import ANON, TASK, _decided_case, _login, _post, admin, sent  # noqa: F401

USERS = [
    {"email": "william@zf.com", "role": "npi_manager", "feedbackScope": ["NA"]},
    {"email": "eric@zf.com", "role": "npi_manager", "feedbackScope": ["AP"]},
    {"email": "phil@zf.com", "role": "npi_manager", "feedbackScope": ["Family"]},
    {"email": "quiet@zf.com", "role": "npi_manager"},  # 没勾 = 不收
    {"email": "gone@zf.com", "role": "npi_manager", "feedbackScope": ["All"], "disabled": True},
    {"email": "buyer@zf.com", "role": "user", "feedbackScope": ["All"]},  # 普通用户勾了也不算
    {"email": "admin@zf.com", "role": "admin"},
]


def _case(region, swat="S1", created="2026-12-01T10:00"):
    return {"id": "C1", "swatId": swat, "region": region, "createdDate": created}


def _sub(family, swat="S1", created="2026-12-01T10:00"):
    return {"status": "Registration Confirmed", "approvedSwatId": swat, "submittedAt": created, "isFamilyCase": family}


def test_recipients_follow_region_and_family_case():
    assert logic.feedback_recipients(_case("NA"), USERS, []) == ["william@zf.com"]
    assert logic.feedback_recipients(_case("EU + NA"), USERS, []) == ["william@zf.com"]  # 多地区：每个都算
    assert logic.feedback_recipients(_case("AP"), USERS, [_sub("Yes")]) == ["eric@zf.com", "phil@zf.com"]
    assert logic.feedback_recipients(_case("AP"), USERS, [_sub("No")]) == ["eric@zf.com"]
    # 没人对上（EU、导入案例没有登记单、地区空着）→ Sourcing admin
    assert logic.feedback_recipients(_case("EU"), USERS, []) == ["admin@zf.com"]
    assert logic.feedback_recipients(_case(""), USERS, []) == ["admin@zf.com"]
    # 勾了 "All" 的在用经理每个案例都收
    everyone = [*USERS, {"email": "lead@zf.com", "role": "npi_manager", "feedbackScope": ["All"]}]
    assert logic.feedback_recipients(_case("EU"), everyone, []) == ["lead@zf.com"]
    assert logic.feedback_recipients(_case("NA"), everyone, []) == ["lead@zf.com", "william@zf.com"]


def test_split_cases_use_the_original_registration_for_family():
    origin = _case("AP")
    split = {"id": "C2", "swatId": "S1-2", "region": "NA", "createdDate": "2026-12-05T08:00", "splitFrom": {"caseId": "C1"}}
    assert logic.case_feedback_tags(split, [_sub("Yes")], [origin, split]) == {"NA", "Family"}


def test_the_admin_sets_the_scope_and_the_feedback_email_follows_it(api_client, admin, sent):  # noqa: F811
    api_client.post("/api/auth/register", json={"email": "william@zf.com", "name": "William"}, headers=ANON)
    r = api_client.put("/api/users/william@zf.com", json={"role": "npi_manager", "feedbackScope": ["Family", "NA", "NA"]}, headers=admin)
    assert r.status_code == 200, r.text
    assert next(u for u in r.json()["users"] if u["email"] == "william@zf.com")["feedbackScope"] == ["NA", "Family"]
    assert api_client.put("/api/users/william@zf.com", json={"feedbackScope": ["Mars"]}, headers=admin).status_code == 422
    # 只有 Sourcing admin 能改账号
    manager = _login(api_client, "william@zf.com", "")
    assert api_client.put("/api/users/william@zf.com", json={"feedbackScope": ["All"]}, headers=manager).status_code == 403

    _decided_case(api_client, admin, [TASK], region="NA")
    fb = _post(api_client, "FU-FB1").json()["feedback"]
    assert fb["notify"]["to"] == "william@zf.com" and sent[-1]["to"] == "william@zf.com"
    # 谁能批准不变：admin 没收到这封，照样能批
    r = api_client.post(f"/api/tasks/FU-FB1/feedback/{fb['id']}/decision",
                        json={"decision": "approved", "finalDocLink": "https://zf.sharepoint.com/final.pptx"}, headers=admin)
    assert r.status_code == 200, r.text
