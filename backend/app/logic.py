"""模板 _template.html 内嵌 JS 业务逻辑的忠实移植。

字段名、取值、嵌套结构、校验文案与模板逐字一致 —— 前端因此零适配。
所有对案例/提交的修改都以 dict 操作完成，持久化由 service 层负责。
"""

from __future__ import annotations

import calendar
import re
import uuid
from copy import deepcopy
from dataclasses import dataclass
from datetime import date, datetime, time, timedelta
from decimal import ROUND_HALF_UP, Decimal
from typing import Any
from urllib.parse import quote, urlsplit
from zoneinfo import ZoneInfo

from . import commodities, owners
from .config import get_settings

# ============================= 常量（与模板 DATA MODEL 一致） =============================

ACTION_TAGS = ["Cost", "Volume", "Timing", "Quality", "Capacity", "Commercial Terms", "Compliance / Documentation"]
# 反馈 PPT 第 4 页：待办的固定分类（编辑页只提供这八个；ACTION_TAGS 是种子数据里的旧标签，旧任务上保留显示）
# 案例地区，按这个顺序存成 "AP + EU + NA + CLS"。v3 Phase-48（领导 2026-11-20）：加 CLS，排在最后，旧数据的写法不变
REGION_CODES = ("AP", "EU", "NA", "CLS")
# v3 Phase-55：以前新案例 / 导入的 Pending 案例预填在 Committee Discussion 里的占位句；现在留空，
# 这个常量只用来认出旧数据（启动时一次性清掉、纪要导出时跳过）
LEGACY_PENDING_DISCUSSION = "Pending for Sourcing Committee Review"
ACTION_CATEGORIES = ["CQA", "Volume", "Technical", "Timing", "Supplier strategy", "BPG", "Saving", "Further VAVE"]
# v3 Phase-18（领导：去掉手点分类，回到自由文本标签，由系统按关键词归类）。
# 规则：任务 / 标签 / 备注里出现关键词即归入该分类；一个待办可落多类，顺序按 ACTION_CATEGORIES。
# 匹配按词首：不超过 4 个字母的关键词要整词匹配（"kw"、"sop" 不能在别的词里误中），更长的按前缀（"sample" 命中 "samples"）。
# 同一份规则随 bootstrap 下发给浏览器（task_rules），编辑页实时预览与服务端保存结果一致。
CATEGORY_KEYWORDS: dict[str, list[str]] = {
    "CQA": ["cqa", "quality", "ppap", "fai", "psw", "apqp", "imds", "sample", "audit", "defect", "capabilit",
            "qualif", "inspect", "reject", "complaint", "8d", "ppm"],
    "Volume": ["volume", "capacit", "quantit", "qty", "demand", "ramp", "forecast", "pcs", "eau"],
    "Technical": ["technical", "drawing", "spec", "specification", "design", "toleranc", "validat", "material",
                  "process", "feasib", "prototyp", "engineer", "test", "tests", "testing", "dv", "pv",
                  "ecm", "ecr"],
    "Timing": ["timing", "deadline", "schedul", "lead time", "leadtime", "sop", "delay", "milestone", "date",
               "dates", "due", "week", "weeks", "kw", "urgent", "asap", "timeline", "eop"],
    "Supplier strategy": ["strateg", "dual source", "second source", "localiz", "localis", "lfl", "local for local",
                          "footprint", "nominat", "supplier base", "award", "phase out", "exit", "allocation"],
    "BPG": ["bpg", "business plan"],
    "Saving": ["saving", "cost", "costs", "price", "pricing", "reduc", "negotiat", "target price", "quote",
               "quotation", "rfq", "payment", "tooling", "amortiz", "amortis", "lta"],
    "Further VAVE": ["vave", "va/ve", "value analysis", "value engineering", "optimi", "idea", "ideas", "redesign"],
}
# 标签的同义词（含模板演示数据的旧标签）：标签整体等于左边的词就直接归类
TAG_SYNONYMS: dict[str, str] = {
    "cqa": "CQA", "quality": "CQA", "compliance / documentation": "CQA", "compliance": "CQA",
    "volume": "Volume", "capacity": "Volume",
    "technical": "Technical", "engineering": "Technical",
    "timing": "Timing", "schedule": "Timing",
    "supplier strategy": "Supplier strategy", "strategy": "Supplier strategy", "sourcing strategy": "Supplier strategy",
    "bpg": "BPG",
    "saving": "Saving", "savings": "Saving", "cost": "Saving", "commercial terms": "Saving", "commercial": "Saving",
    "further vave": "Further VAVE", "vave": "Further VAVE", "va/ve": "Further VAVE",
}
# 待办负责人的职能（v3 Phase-18，领导：Add function for the task owner）。编辑页给建议、可自由输入；
# Dashboard 的 "actions by function" 按这个字段分组
FUNCTIONS = ["Purchasing", "Supplier Quality", "Engineering", "Logistics", "Program Management",
             "Finance", "Sales", "Manufacturing", "Quality"]
CONTACTS = {
    "W. Chen": "w.chen@zf.com", "M. Okafor": "m.okafor@zf.com", "L. Novak": "l.novak@zf.com",
    "R. Fischer": "r.fischer@zf.com", "S. Iyer": "s.iyer@zf.com", "J. Park": "j.park@zf.com",
    "A. Baptiste": "a.baptiste@zf.com", "H. Meyer": "h.meyer@zf.com", "K. Reyes": "k.reyes@zf.com",
}
REMINDER_DEFAULTS: dict[str, Any] = {
    "enabled": True, "daysBefore": 0, "onDueDate": True, "overdueEveryDays": 1,
    "channel": "Email + Teams", "alwaysCc": "", "lastRunDate": None, "lastSendDate": None, "lastRun": None,
}

# 登记截止（反馈 PPT 第 2 页）：会议固定周三，截止 = 会前 daysBefore 天的 cutoffTime；timezone 空 = 服务器时区。
# 默认沿用模板：周一 23:59 —— 管理员可在 Dashboard 改成如 "会前 1 天 18:00 Europe/Berlin"
REGISTRATION_DEFAULTS: dict[str, Any] = {"daysBefore": 2, "cutoffTime": "23:59", "timezone": "", "updatedAt": ""}
MEETING_WEEKDAY = 2  # 周三（Mon=0）

# 汇率表按财务 OP 表的记法（v3 Phase-12）：perEur 里存 "1 EUR = X 外币" 的十进制文本（如 {"USD": "1.17"}），
# 折算用除法；欧元恒为 1。早期存的是 rates（"1 外币 = r EUR"），读出时由 normalize_fx_settings 换算
FX_DEFAULTS: dict[str, Any] = {"basis": "", "perEur": {}, "updatedAt": ""}
# 折算后的记录上与金额相关的字段；登记确认成案例时原样带过去
SPEND_META_KEYS = ("spendCurrency", "fx", "peakYearSpendEntered", "lifetimeSpendEntered")

# 反馈 PPT 第 2、3 页：商务字段。金额类按提交币种填写、折算欧元后存文本（保留 4 位小数），原币存 *Entered
BPG_THRESHOLD_EUR = 3_000_000  # Lifetime Spend 超过这个数（欧元）必须有 BPG
# v3 Phase-45：Decision Level 按 bundle Lifetime Spend（欧元）门槛定，来自 BU Sourcing Meeting 幻灯片（2025-10）
# 的 Sourcing Thresholds (€)：≥ 1.500k PV lifecycle → BU Sourcing Meeting（即 Level 2）；≥ 750k → Level 3；其余 Level 4
DECISION_LEVEL_FLOORS_EUR = ((1_500_000, "Level 2"), (750_000, "Level 3"))
LOWEST_DECISION_LEVEL = "Level 4"
# 反馈人 MM 模板（2026-09-24）：件价、模具费、产量按零件行记录；单零件记录同时放在顶层
# （与 partNumber / peakYearSpend 的模板约定一致），多零件记录顶层置 None、以行为准。
ROW_MONEY_KEYS = ("pcPriceCQA", "supplierPriceLanded", "toolingCQA", "supplierToolingCost")
# v3 Phase-15：项目 / 寻源类型 / 推荐供应商按零件行；金额（Peak Year / Lifetime Spend）按整个 bundle 在案例级
ROW_BUNDLE_KEYS = ("project", "sourcingType", "recommendedSupplier")
ROW_SPEND_KEYS = ("peakYearSpend", "lifetimeSpend", "peakYearSpendEntered", "lifetimeSpendEntered")
ROW_INT_KEYS = ("averageVolume", "lifetimeVolume")
ROW_COMMERCIAL_KEYS = (*ROW_MONEY_KEYS, *(f"{k}Entered" for k in ROW_MONEY_KEYS), *ROW_INT_KEYS)
COMMERCIAL_MONEY_KEYS = (*ROW_MONEY_KEYS, "amortizationTotal")
COMMERCIAL_KEYS = (
    *COMMERCIAL_MONEY_KEYS, *(f"{k}Entered" for k in COMMERCIAL_MONEY_KEYS), *ROW_INT_KEYS,
    "toolingPayment", "bpgAvailable", "fraAvailable", "belowCQA", "cqaJustification", "strategicSupplier",
    "ltaAvailable", "fotLeadTimeWeeks", "ppapLeadTimeWeeks", "amortizationPcs", "amortizationPerPc",
    "usmcaEligible", "annualCapacity", "lifetimeCapacity",
)

URL_RE = re.compile(r"^https?://\S+$", re.IGNORECASE)
ISO_DATE_RE = re.compile(r"^\d{4}-\d{2}-\d{2}$")


def valid_http_url(value: str) -> bool:
    """只接受带主机名的 HTTP(S) 链接，不将浏览器会重新解释的控制字符视为 URL。"""
    if not URL_RE.fullmatch(value) or any(ord(ch) < 32 or ord(ch) == 127 for ch in value):
        return False
    if any(ch in value for ch in '\\<>"'):
        return False
    try:
        parsed = urlsplit(value)
        return bool(parsed.hostname) and (parsed.port is None or 0 < parsed.port <= 65535)
    except ValueError:
        return False


def _days_until_due(today: str, due: Any) -> int | None:
    if not isinstance(due, str) or not ISO_DATE_RE.fullmatch(due):
        return None
    try:
        return days_between_iso(today, due)
    except ValueError:
        # 历史版本只检验字符串形状；一条不存在的日期不能中断整批提醒。
        return None

# ============================= 时间与格式 =============================


def app_tz() -> ZoneInfo:
    """参考时区可配（SC_TIMEZONE，默认北美东部，模板原设定）。"""
    return ZoneInfo(get_settings().timezone)


def na_now() -> datetime:
    return datetime.now(app_tz())


def today_iso() -> str:
    d = na_now()
    return f"{d.year}-{d.month:02d}-{d.day:02d}"


def days_between_iso(a: str, b: str) -> int:
    return (date.fromisoformat(b) - date.fromisoformat(a)).days


def _month_abbr(d: datetime) -> str:
    return calendar.month_name[d.month][:3]


def _clock(d: datetime) -> str:
    h = d.hour % 12 or 12
    return f"{h}:{d.minute:02d} {'AM' if d.hour < 12 else 'PM'}"


def fmt_when(d: datetime) -> str:
    """日志时间戳，对应 JS toLocaleString({month:'short',day:'numeric',hour:'numeric',minute:'2-digit'})。"""
    return f"{_month_abbr(d)} {d.day}, {_clock(d)}"


def fmt_submitted_at(d: datetime) -> str:
    """提交时间戳，对应 JS toLocaleString({month:'short',day:'numeric',year:'numeric',hour,minute})。"""
    return f"{_month_abbr(d)} {d.day}, {d.year}, {_clock(d)}"


def _cutoff_tz(settings: dict) -> ZoneInfo:
    return ZoneInfo(settings.get("timezone") or get_settings().timezone)


def registration_cutoff(meeting_date: date, settings: dict) -> datetime:
    """某次会议的登记截止时刻（带时区）。"""
    hh, mm = (int(x) for x in str(settings.get("cutoffTime") or "23:59").split(":"))
    cutoff_date = meeting_date - timedelta(days=int(settings.get("daysBefore") or 2))
    return datetime.combine(cutoff_date, time(hh, mm), tzinfo=_cutoff_tz(settings))


def registration_open(meeting_date: date, settings: dict, now: datetime | None = None) -> bool:
    """截止那一分钟内仍算开放（now <= cutoff）。"""
    return (now or na_now()) <= registration_cutoff(meeting_date, settings)


def cutoff_label(settings: dict) -> str:
    """给人看的规则文本，如 "Monday 23:59 (America/New_York)"。"""
    weekday = (MEETING_WEEKDAY - int(settings.get("daysBefore") or 2)) % 7
    return f"{calendar.day_name[weekday]} {settings.get('cutoffTime') or '23:59'} ({_cutoff_tz(settings).key})"


def cutoff_moment_label(meeting_date: date, settings: dict) -> str:
    """某次会议截止时刻的文本，如 "Mon, Sep 28, 2026 23:59 (America/New_York)"。"""
    c = registration_cutoff(meeting_date, settings)
    return f"{calendar.day_abbr[c.weekday()]}, {calendar.month_abbr[c.month]} {c.day}, {c.year} {c:%H:%M} ({c.tzinfo.key})"


def wk(w: int, year: int | None = None) -> str:
    # ISO 周（KW）标签，如 "2026-KW40"。year 缺省随当前日期走（v3 Phase-18：导入了往年历史后，有记录的地方传 meetingYear）
    return f"{int(year) if year else na_now().isocalendar().year}-KW{w:02d}"


def case_year(record: dict) -> int | None:
    """案例的会议年份：meetingYear，缺的按会议日期的 ISO 年算；都没有（模板演示数据）返回 None。"""
    if record.get("meetingYear"):
        return int(record["meetingYear"])
    meeting = meeting_date(record)
    return meeting.isocalendar().year if meeting else None


def week_label(record: dict) -> str:
    return wk(int(record.get("weekNum") or 0), case_year(record))


# ---- 待办分类（v3 Phase-18）：按关键词自动判定，编辑页只填自由文本标签 ----

def _keyword_pattern(keyword: str) -> re.Pattern[str]:
    escaped = re.escape(keyword)
    # 短关键词整词匹配，但后面允许跟数字（"KW45"、"8D"）；长关键词按前缀
    return re.compile(rf"(?<![a-z0-9]){escaped}(?![a-z])" if len(keyword) <= 4 else rf"(?<![a-z0-9]){escaped}")


_CATEGORY_PATTERNS = [(category, [_keyword_pattern(k) for k in keywords]) for category, keywords in CATEGORY_KEYWORDS.items()]


def categorize_task(task: dict) -> list[str]:
    """任务 / 标签 / 备注 → 命中的固定分类（按 ACTION_CATEGORIES 顺序）；什么都没命中返回 []。"""
    tags = [str(t).strip().lower() for t in task.get("tags") or [] if str(t).strip()]
    text = " ".join([str(task.get("task") or ""), " ".join(tags), str(task.get("notes") or "")]).lower()
    hits = {TAG_SYNONYMS[t] for t in tags if t in TAG_SYNONYMS}
    hits.update(category for category, patterns in _CATEGORY_PATTERNS if any(p.search(text) for p in patterns))
    return [c for c in ACTION_CATEGORIES if c in hits]


def task_categories(task: dict) -> list[str]:
    """保存时写入的 categories；旧记录没有就按同一规则现算。"""
    saved = task.get("categories")
    return list(saved) if isinstance(saved, list) else categorize_task(task)


def task_rules() -> dict:
    """随 bootstrap 下发给浏览器：编辑页实时预览用同一套关键词，和服务端保存结果一致。"""
    return {"categories": ACTION_CATEGORIES, "keywords": CATEGORY_KEYWORDS, "tagSynonyms": TAG_SYNONYMS, "functions": FUNCTIONS}


def iso_week_of_record(record: dict) -> int:
    """v3 Phase-13：把按模板周（1 月 1 日起每 7 天）存的记录换成 ISO 周号。

    有会议日期（meetingDateISO，或 "Wed, Oct 7, 2026" 这样的 meetingDateLabel）按日期算；没有日期的
    是模板演示数据（2026 年，1 月 1 日是周四），模板第 w 周的周三落在 ISO 第 w + 1 周，上限 53。"""
    meeting = meeting_date(record)
    if meeting is not None:
        return meeting.isocalendar().week
    return min(int(record.get("weekNum") or 1) + 1, 53)


def meeting_date(record: dict) -> date | None:
    iso = record.get("meetingDateISO") or ""
    if ISO_DATE_RE.match(iso):
        try:
            return date.fromisoformat(iso)
        except ValueError:
            pass
    try:
        return datetime.strptime(record.get("meetingDateLabel") or "", "%a, %b %d, %Y").date()  # noqa: DTZ007 只取日期，不涉及时刻
    except ValueError:
        return None

# ============================= 基础规则 =============================


def rate_text(rate: Decimal) -> str:
    """汇率存成不带多余 0 的十进制文本：Decimal("0.9200") → "0.92"，Decimal("1.0") → "1"。"""
    return format(rate.normalize(), "f")


@dataclass(frozen=True)
class Fx:
    """一条折算规则。per_eur 是财务 OP 记法 "1 EUR = X 外币"，按除法折算（汇率表与新记录都用它）；
    legacy_rate 是 v3 Phase-2 早期记录上的 "1 外币 = r EUR"，按乘法，只为读这些记录。"""

    per_eur: Decimal = Decimal(1)
    legacy_rate: Decimal | None = None

    def eur(self, amount: Decimal) -> Decimal:
        """未取整的欧元金额；取整由调用方决定（支出取整欧元，件价保留 4 位小数）。"""
        if self.legacy_rate is not None:
            return amount * self.legacy_rate
        return amount / self.per_eur


EUR_FX = Fx()


def fx_rate(fx_settings: dict, currency: str) -> Fx | None:
    """按汇率表取 currency 的折算规则；欧元恒为 1，未设置汇率时返回 None。"""
    if currency == "EUR":
        return EUR_FX
    per_eur = (fx_settings.get("perEur") or {}).get(currency)
    return Fx(per_eur=Decimal(per_eur)) if per_eur else None


def fx_of(snapshot: dict | None) -> Fx:
    """记录上的汇率快照 → 折算规则。没有快照（旧美元数据）按 1 处理，金额原样。"""
    if not snapshot:
        return EUR_FX
    if snapshot.get("perEur"):
        return Fx(per_eur=Decimal(snapshot["perEur"]))
    if snapshot.get("rate"):
        return Fx(legacy_rate=Decimal(snapshot["rate"]))
    return EUR_FX


def normalize_fx_settings(doc: dict) -> dict:
    """早期汇率表（rates："1 外币 = r EUR"，6 位小数的倒数）换成 OP 记法，取 4 位小数（0.854701 → 1.17）。"""
    if "perEur" in doc or not doc.get("rates"):
        return {k: v for k, v in doc.items() if k != "rates"}
    per_eur = {code: rate_text((1 / Decimal(rate)).quantize(Decimal("0.0001"), rounding=ROUND_HALF_UP))
               for code, rate in doc["rates"].items() if rate}
    return {**{k: v for k, v in doc.items() if k != "rates"}, "perEur": per_eur}


def to_eur(amount: int, fx: Fx) -> int:
    """折算到整欧元，四舍五入（ROUND_HALF_UP）；用 Decimal 计算，避免 8.3 这类汇率的浮点误差。"""
    return int(fx.eur(Decimal(amount)).quantize(Decimal(1), rounding=ROUND_HALF_UP))


def convert_spend(parts: list[dict], fx: Fx, peak: int, life: int) -> dict:
    """v3 Phase-15：Peak Year / Lifetime Spend 按整个 bundle 填一个（原币），折算成欧元，原币另存为 *Entered；
    零件行只折算件价 / 模具费，不再带金额（旧记录行上的金额由 convert_legacy_record 处理）。"""
    converted = [{**{k: v for k, v in p.items() if k not in ROW_SPEND_KEYS}, **_row_amounts(p, fx)} for p in parts]
    return {
        "partNumbers": converted,
        "peakYearSpend": to_eur(peak, fx), "lifetimeSpend": to_eur(life, fx),
        "peakYearSpendEntered": peak, "lifetimeSpendEntered": life,
    }


def _convert_legacy_rows(parts: list[dict], fx: Fx) -> dict:
    """Phase-15 之前的记录：金额在零件行上，逐行折算、合计取各行欧元之和（明细与合计逐行对得上）。"""
    converted = []
    for p in parts:
        peak, life = int(p.get("peakYearSpend") or 0), int(p.get("lifetimeSpend") or 0)
        converted.append({**p, "peakYearSpend": to_eur(peak, fx), "lifetimeSpend": to_eur(life, fx),
                          "peakYearSpendEntered": peak, "lifetimeSpendEntered": life, **_row_amounts(p, fx)})
    return {
        "partNumbers": converted,
        "peakYearSpend": sum(p["peakYearSpend"] for p in converted),
        "lifetimeSpend": sum(p["lifetimeSpend"] for p in converted),
        "peakYearSpendEntered": sum(p["peakYearSpendEntered"] for p in converted),
        "lifetimeSpendEntered": sum(p["lifetimeSpendEntered"] for p in converted),
    }


def bundle_rows(rows: list[dict], defaults: dict) -> list[dict]:
    """零件行的项目 / 寻源类型 / 推荐供应商：行上留空的沿用案例级值（旧客户端只填案例级）。"""
    return [{**p, **{k: (p.get(k) or "").strip() or (defaults.get(k) or "").strip() for k in ROW_BUNDLE_KEYS}} for p in rows]


def bundle_summary(rows: list[dict]) -> dict:
    """案例级的项目 / 寻源类型 / 推荐供应商 = 各零件行去重后按出现顺序用 ", " 连接（页面列表、搜索与导出回退用）。"""
    out: dict[str, str] = {}
    for key in ROW_BUNDLE_KEYS:
        seen: list[str] = []
        for p in rows:
            v = (p.get(key) or "").strip()
            if v and v not in seen:
                seen.append(v)
        out[key] = ", ".join(seen)
    return out


def bundle_rows_error(rows: list[dict]) -> str | None:
    if any(not p.get(k) for p in rows for k in ROW_BUNDLE_KEYS):
        return "⚠ Please fill in Project, Sourcing Type and Recommended Supplier for every part number row before submitting."
    return None


def _row_amounts(p: dict, fx: Fx) -> dict:
    """零件行上的件价 / 模具费折算欧元存文本（4 位小数），原币另存 *Entered；产量原样。"""
    out: dict[str, Any] = {}
    for key in ROW_MONEY_KEYS:
        raw = p.get(key)
        amount = Decimal(str(raw)) if raw not in (None, "") else None
        out[key] = money_text(convert_money(amount, fx)) if amount is not None else None
        out[f"{key}Entered"] = money_text(amount) if amount is not None else None
    for key in ROW_INT_KEYS:
        out[key] = p.get(key) if p.get(key) not in (None, "") else None
    return out


def part_number_lines(record: dict) -> list[dict]:
    """记录的零件行：多零件用 partNumbers；单零件（案例上 partNumbers 为 None）由顶层字段拼出一行。"""
    lines = record.get("partNumbers")
    if lines:
        return lines
    keys = ("partNumber", "partDescription", *ROW_BUNDLE_KEYS, *ROW_SPEND_KEYS, *ROW_COMMERCIAL_KEYS)
    return [{k: record.get(k) for k in keys if k in record}]


def sync_row_commercial(record: dict, rows: list[dict]) -> None:
    """单零件：行上的件价 / 模具费 / 产量同时放到记录顶层；多零件：顶层置 None，以行为准。"""
    single = rows[0] if len(rows) == 1 else None
    for key in ROW_COMMERCIAL_KEYS:
        record[key] = deepcopy(single.get(key)) if single is not None else None


def decision_level_for(lifetime_spend_eur: int) -> str:
    """v3 Phase-45：bundle Lifetime Spend（整欧元）→ Decision Level；门槛含下限（正好 1,500,000 是 Level 2）。"""
    for floor, level in DECISION_LEVEL_FLOORS_EUR:
        if lifetime_spend_eur >= floor:
            return level
    return LOWEST_DECISION_LEVEL


def money_text(amount: Decimal) -> str:
    """金额存成不带多余 0 的十进制文本：Decimal("9.6600") → "9.66"，Decimal("1500.00") → "1500"。"""
    return format(amount.normalize(), "f")


def convert_money(amount: Decimal, fx: Fx) -> Decimal:
    """件价 / 模具费折算欧元：保留 4 位小数，ROUND_HALF_UP。"""
    return fx.eur(amount).quantize(Decimal("0.0001"), rounding=ROUND_HALF_UP)


def commercial_problems(b: dict, lifetime_spend_eur: int | None) -> list[str]:
    """商务字段门禁：返回全部问题（v3 Phase-19：一次列全）。文案与前端提交页一致。
    lifetime_spend_eur 为 None（汇率缺失、折算不了）时跳过 BPG 门槛。"""
    out: list[str] = []
    rows = b.get("partNumbers") or []
    if not rows or any(row.get(k) in (None, "") for row in rows for k in ROW_MONEY_KEYS):
        out.append("⚠ Please fill in Pc Price CQA, Supplier Price (landed), Tooling CQA and Supplier Tooling Cost "
                   "for every part number row before submitting (enter 0 if not applicable).")
    if not b.get("toolingPayment"):
        out.append("⚠ Please select the Tooling Payment (Lumpsum, MPC or No tooling involved) before submitting.")
    if lifetime_spend_eur is not None and lifetime_spend_eur > BPG_THRESHOLD_EUR:
        if not b.get("bpgAvailable"):
            out.append("⚠ Lifetime Spend is above 3 Mio EUR — please answer whether a BPG is available.")
        elif b.get("bpgAvailable") == "No":
            out.append("⚠ This case cannot be registered: Lifetime Spend above 3 Mio EUR requires an available BPG.")
    if b.get("decisionLevel") == "Level 2":
        if not b.get("fraAvailable"):
            out.append("⚠ Please answer whether an FRA is available (required for Level 2 cases).")
        elif b.get("fraAvailable") == "No":
            out.append("⚠ This case cannot be registered: a Level 2 case requires an available FRA.")
    if b.get("belowCQA") == "No" and not (b.get("cqaJustification") or "").strip():
        out.append("⚠ Please provide a justification when the price is not below CQA.")
    return out


def validate_commercial(b: dict, lifetime_spend_eur: int) -> str | None:
    """兼容旧调用：全部问题换行连接；None 表示通过。"""
    return "\n".join(commercial_problems(b, lifetime_spend_eur)) or None


def commercial_state_problems(c: dict) -> list[str]:
    msg = validate_commercial_state(c)
    return msg.split("\n") if msg else []


def validate_commercial_state(c: dict) -> str | None:
    """案例编辑后的商务门槛：明确答 No 的拒绝，留空放行（没有这些字段的旧案例仍可编辑）。

    与 validate_commercial 的区别：提交时四个价格与 Tooling Payment 必填，编辑时不强求，
    否则登记在商务字段之前的案例连决议都记录不了。"""
    out: list[str] = []
    if (c.get("spendCurrency") == "EUR" and int(c.get("lifetimeSpend") or 0) > BPG_THRESHOLD_EUR
            and c.get("bpgAvailable") == "No"):
        out.append("⚠ Lifetime Spend above 3 Mio EUR requires an available BPG — set BPG available to Yes, or leave it blank.")
    if c.get("decisionLevel") == "Level 2" and c.get("fraAvailable") == "No":
        out.append("⚠ A Level 2 case requires an available FRA — set FRA available to Yes, or leave it blank.")
    if c.get("belowCQA") == "No" and not (c.get("cqaJustification") or "").strip():
        out.append("⚠ Please provide a justification when the price is not below CQA.")
    return "\n".join(out) or None


def commercial_fields(b: dict, fx: Fx) -> dict:
    """把请求里的案例级商务字段整理成记录字段：金额折算欧元存文本、原币另存，摊销单价按欧元总额 / 件数算出。
    零件行上的件价 / 模具费由 convert_spend 处理，再由 sync_row_commercial 同步到顶层。"""
    out: dict[str, Any] = {}
    for key in ("amortizationTotal",):
        raw = b.get(key)
        amount = Decimal(str(raw)) if raw is not None else None
        out[key] = money_text(convert_money(amount, fx)) if amount is not None else None
        out[f"{key}Entered"] = money_text(amount) if amount is not None else None
    for key in ("toolingPayment", "bpgAvailable", "fraAvailable", "belowCQA", "strategicSupplier",
                "ltaAvailable", "usmcaEligible"):
        out[key] = b.get(key) or ""
    out["cqaJustification"] = (b.get("cqaJustification") or "").strip()
    for key in ("fotLeadTimeWeeks", "ppapLeadTimeWeeks", "amortizationPcs", "annualCapacity", "lifetimeCapacity"):
        out[key] = b.get(key) if b.get(key) is not None else None
    out["amortizationPerPc"] = amortization_per_pc(out["amortizationTotal"], out["amortizationPcs"])
    return out


def amortization_per_pc(total_eur: str | None, pcs: int | None) -> str:
    """摊销单价 = 欧元总额 / 件数，4 位小数；缺一项时为空文本。"""
    if total_eur is None or not pcs:
        return ""
    return money_text((Decimal(total_eur) / pcs).quantize(Decimal("0.0001"), rounding=ROUND_HALF_UP))


def convert_legacy_record(record: dict, fx_snapshot: dict, when: str) -> bool:
    """v3 Phase-12：旧美元记录（没有 spendCurrency）一次性换算成欧元；已有币种的返回 False、原样不动。

    与新提交同一套规则：逐行折算、合计 = 各行欧元之和，原美元金额留在 *Entered；记录带上汇率快照
    与换算时间（when），之后编辑按美元填写、沿用这个汇率（apply_case_edit）。"""
    if record.get("spendCurrency"):
        return False
    fx = fx_of(fx_snapshot)
    has_rows = bool(record.get("partNumbers"))
    spend = _convert_legacy_rows(part_number_lines(record), fx)
    if has_rows:
        record["partNumbers"] = spend["partNumbers"]
    # 单零件的金额在记录顶层：案例的 partNumbers 为 None，模板演示数据里的提交单干脆没有这个键
    for key in ("peakYearSpend", "lifetimeSpend", "peakYearSpendEntered", "lifetimeSpendEntered"):
        record[key] = spend[key]
    sync_row_commercial(record, spend["partNumbers"])
    amortization = record.get("amortizationTotal")
    if amortization not in (None, ""):
        entered = Decimal(str(amortization))
        record["amortizationTotal"] = money_text(convert_money(entered, fx))
        record["amortizationTotalEntered"] = money_text(entered)
        record["amortizationPerPc"] = amortization_per_pc(record["amortizationTotal"], record.get("amortizationPcs"))
    record["spendCurrency"] = "EUR"
    record["fx"] = {**fx_snapshot, "convertedAt": when}
    return True


def rollup_action_status(follow_ups: list[dict] | None) -> str | None:
    if not follow_ups:
        return None
    statuses = [t.get("status") for t in follow_ups]
    if "Overdue" in statuses:
        return "Overdue"
    if "Open" in statuses:
        return "Open"
    return "Closed"


def closing_tasks_closes_case(decision: str | None) -> bool:
    """待办全部关闭即结案、必须先有 Final PPT（规则 2）。v3 Phase-41：Pending 案例还没决议，待办全关不算结案。"""
    return decision != "PENDING"


def closing_evidence(case: dict) -> list[dict]:
    """v3 Phase-50：关闭待办时被批准的那条反馈带的附件（会议纪要、邮件等），同样算结案凭证。"""
    out: list[dict] = []
    for task in case.get("followUps") or []:
        closing_id = (task.get("closure") or {}).get("feedbackId")
        for fb in task.get("feedback") or []:
            if closing_id and fb.get("id") == closing_id:
                out.extend(fb.get("files") or [])
    return out


def has_final_files(case: dict) -> bool:
    """v3 Phase-50：案例上传过结案文件（finalDocFiles），或关闭待办的反馈带了附件。
    v3 Phase-52：没关的待办已转到这个案例后来的一次登场（followUpsMoved）——结案在那一次，这一次不再要求最终文件。"""
    return bool(case.get("finalDocFiles")) or bool(closing_evidence(case)) or follow_ups_moved_on(case)


def has_final_files_for_edit(case: dict, follow_ups: list[dict]) -> bool:
    """编辑保存时的规则 2：结案文件与关闭待办的反馈附件看库里的案例（编辑请求里的待办不带反馈记录），
    Phase-52 的豁免按这次要存的待办判断（新加的待办不在豁免之内）。"""
    return (bool(case.get("finalDocFiles")) or bool(closing_evidence(case))
            or follow_ups_moved_on({**case, "followUps": follow_ups}))


def follow_ups_moved_on(case: dict) -> bool:
    """v3 Phase-52：这次登场没关的待办已转走、剩下的都是转走那一刻已关闭的（keptTaskIds）。
    之后在这次登场上新加的待办不在豁免之内，关完照样要最终文件。"""
    moved = case.get("followUpsMoved") or []
    if not moved:
        return False
    kept = {i for m in moved for i in m.get("keptTaskIds") or []}
    return all(t.get("id") in kept for t in case.get("followUps") or [])


def has_final_doc(case: dict, link: str = "") -> bool:
    """规则 2 满足与否：这次给的链接、案例已有的链接，或上面的文件，任一即可（v3 Phase-50 之前只认链接）。"""
    return bool(link.strip() or (case.get("finalDocLink") or "").strip() or has_final_files(case))


def email_for(name: str | None) -> str:
    if not name:
        return ""
    if name in CONTACTS:
        return CONTACTS[name]
    if "@" in name:
        return name.strip()
    # 不按姓名猜地址：猜出的域名常常不对（如 zf-lifetec.com），宁可显示 "no email on file"
    return ""


def task_recipient(t: dict) -> dict:
    notify = t.get("notify") or t.get("responsible") or ""
    return {
        "name": notify,
        "email": t.get("notifyEmail") or email_for(notify),
        "cc": t.get("cc") or "",
        "channel": t.get("channel") or "Email + Teams",
    }


def case_link(c: dict, base_url: str = "") -> str:
    """提醒 / 通知信里的 "Open Action Case" 链接。"""
    return base_url.rstrip("/") + "/#case/" + quote(c.get("swatId", ""), safe="")


def reminder_message(c: dict, t: dict, base_url: str = "") -> str:
    """Email/Teams 共用的一封信 —— 不打开驾驶舱也有足够上下文采取行动。"""
    pns = c.get("partNumbers")
    more = f" (+{len(pns) - 1} more)" if pns and len(pns) > 1 else ""
    return "\n".join([
        "Follow-up Task for Sourcing Case",
        "",
        "Part Description: " + (c.get("partDescription") or "—"),
        "Part Number: " + (c.get("partNumber") or "—") + more,
        "SWAT Case: " + c.get("swatId", ""),
        "",
        "Follow-up Task: " + (t.get("task") or "—"),
        "Note: " + (t.get("notes") or "—"),
        "",
        "Due Date: " + (t.get("dueDate") or "—"),
        "Owner: " + (owners.task_owner(t) or "—"),  # v3 Phase-29：全名
        "",
        "Open Action Case: " + case_link(c, base_url),
    ])


def decision_email(sub: dict, approved: bool, base_url: str = "") -> tuple[str, str]:
    """审批结果邮件（确认/退回）—— 提交页承诺的 "You'll be notified by email"。
    与 reminder_message 同一信件风格：不打开驾驶舱也有足够上下文。"""
    pns = sub.get("partNumbers")
    more = f" (+{len(pns) - 1} more)" if pns and len(pns) > 1 else ""
    cid = sub.get("approvedSwatId") or sub.get("caseId") or "—"
    head = [
        "Part Description: " + (sub.get("partDescription") or "—"),
        "Part Number: " + (sub.get("partNumber") or "—") + more,
        "SWAT Case: " + cid,
        "Recommended Supplier: " + (sub.get("recommendedSupplier") or "—"),
        "Submitted: " + (sub.get("submittedAt") or "—") + " by " + (sub.get("submitterName") or "—"),
    ]
    if approved:
        subject = f"Registration Confirmed — Sourcing Case {cid}"
        body = "\n".join([
            "Sourcing Case Registration — Confirmed",
            "",
            *head,
            "",
            "Your registration was confirmed by the SBS Procurement approver. The case now enters",
            "the Database with Sourcing Decision = Pending; the Sourcing Committee will decide later.",
            "",
            "Open Case: " + base_url.rstrip("/") + "/#case/" + quote(str(cid), safe=""),
        ])
    else:
        subject = f"Registration Returned — Sourcing Case {cid}"
        body = "\n".join([
            "Sourcing Case Registration — Returned",
            "",
            *head,
            "",
            "Your registration was returned by the SBS Procurement approver.",
            "",
            "Reason for return:",
            sub.get("rejectReason") or "—",
            "",
            "Please revise the registration and submit it again from the Submit page:",
            base_url.rstrip("/"),
        ])
    return subject, body


def normalize_case_no(v: str | None) -> str:
    v = (v or "").strip()
    m = re.match(r"^swat[\s-]*(\d+)$", v, re.IGNORECASE)
    return f"SWAT-{m.group(1)}" if m else v


def case_no_status(cases: list[dict], v: str | None) -> dict | None:
    cid = normalize_case_no(v)
    if not cid:
        return None
    n = sum(1 for c in cases if c.get("swatId") == cid)
    return {"id": cid, "existing": n > 0, "priorEntries": n}


def next_sub_id(submissions: list[dict]) -> str:
    nums = [int(str(s["subId"]).replace("SUB-", "")) for s in submissions if str(s.get("subId", "")).replace("SUB-", "").isdigit()]
    return f"SUB-{(max(nums) if nums else 0) + 1:04d}"


def next_swat_id(cases: list[dict], submissions: list[dict]) -> str:
    nums = [int(str(c["swatId"]).replace("SWAT-", "")) for c in cases if str(c.get("swatId", "")).replace("SWAT-", "").isdigit()]
    nums += [int(str(s["approvedSwatId"]).replace("SWAT-", "")) for s in submissions
             if s.get("approvedSwatId") and str(s["approvedSwatId"]).replace("SWAT-", "").isdigit()]
    return f"SWAT-{(max(nums) if nums else 10000) + 1}"


def next_case_row_id(cases: list[dict]) -> str:
    nums = [int(c["id"][1:]) for c in cases if str(c.get("id", "")).startswith("C") and str(c["id"][1:]).isdigit()]
    return f"C{(max(nums) if nums else 0) + 1:04d}"

# ============================= 案例构造与种子补齐 =============================


def mk_case(o: dict, all_cases: list[dict]) -> dict:
    """对应 JS mkCase：默认值 + 覆盖；行号自动递增、永不复用。"""
    base: dict[str, Any] = {
        "id": next_case_row_id(all_cases),
        "weekNum": 1, "caseNumber": 1, "swatId": "", "partNumber": "", "partDescription": "",
        "region": "AP", "project": "", "family": "", "cluster": "", "parentPF": "", "partFamilyCode": "",
        "sourcingType": "New", "recommendedSupplier": "", "presenter": "", "decisionLevel": "Level 2",
        "peakYearSpend": 0, "leadTime": "", "lifetimeSpend": 0,
        "committeeDiscussion": "", "meetingDecision": "APPROVED",
        "caseStatus": "Open", "actionStatus": None,
        "meetingDateLabel": None, "partNumbers": None, "createdDate": None, "submitterComments": "",
        "finalDocLink": "",  # 案例最终 PPT/支撑文件链接；全部待办 Closed 时必填
        "sourcingPresentationLink": "",  # 寻源演示文稿链接；记录任何非 Pending 决议时必填
        "followUps": [],
        "closure": {"status": "Open", "closureDate": "—", "closureComment": "—", "closureEvidence": "—"},
        "meetingLink": "#",
    }
    base.update(o)
    return base


def seed_final_doc_links(cases: list[dict]) -> None:
    for c in cases:
        if c.get("actionStatus") == "Closed" and not c.get("finalDocLink"):
            c["finalDocLink"] = f"https://zf.sharepoint.com/sites/SourcingCommittee/{wk(c['weekNum'])}/{c['swatId']}_Final.pptx"


def seed_presentation_links(cases: list[dict]) -> None:
    for c in cases:
        if c.get("meetingDecision") != "PENDING" and not c.get("sourcingPresentationLink"):
            c["sourcingPresentationLink"] = f"https://zf.sharepoint.com/sites/SourcingCommittee/{wk(c['weekNum'])}/{c['swatId']}_SourcingPresentation.pptx"

# ============================= 详情编辑：三条规则与合并 =============================


def case_edit_problems(b: dict, *, imported: bool = False, has_files: bool = False,
                       has_final_files: bool = False) -> list[str]:
    """编辑保存的全部问题（v3 Phase-19：一次列全，不再修一条弹一条），文案与前端 saveCaseBtn 一致。

    imported=True（v3 Phase-17，从周会 Excel 导入的历史案例）：Excel 里没有演示文稿链接，规则 1 不强求。
    has_files=True（v3 Phase-19）：案例上已有上传 / 挂接的演示文件，等同于提供了演示文稿，规则 1 满足。
    has_final_files=True（v3 Phase-50）：案例上已有结案文件或关闭待办的反馈附件，规则 2 满足。"""
    out: list[str] = []
    presentation = (b.get("sourcingPresentationLink") or "").strip()
    final_doc = (b.get("finalDocLink") or "").strip()
    follow_ups = b.get("followUps") or []
    # 规则 1：记录任何非 Pending 决议必须有寻源演示文稿（链接或上传的文件）。
    # v3 Phase-39：Level 4 案例不强制（领导 2026-10-29：L4 很多没有演示文稿，否则点不成 Approved）
    if (b.get("meetingDecision") != "PENDING" and b.get("decisionLevel") != "Level 4"
            and not presentation and not imported and not has_files):
        out.append("A Sourcing Decision cannot be saved without the Sourcing Presentation — "
                   "enter the Sourcing Presentation Link, or add the presentation file under Sourcing Presentation Files.")
    if presentation and not valid_http_url(presentation):
        out.append("The Sourcing Presentation Link must be a full URL (starting with http:// or https://).")
    # 反馈 #2：区域至少一个（前端也拦，服务端是权威）。
    if not (b.get("region") or "").strip():
        out.append("Select at least one Region.")
    # 模板原有的规则 0（Pending 案例不能带待办）v3 Phase-41 取消：领导 2026-10-29，上过会、批准前还有待办的案例保持 Pending。
    # 反馈 #8：未关闭的待办必须有收件邮箱，提醒才发得出去（系统不再按姓名猜测）。
    for i, task in enumerate(follow_ups, start=1):
        if task.get("status") != "Closed" and not (task.get("notifyEmail") or "").strip():
            out.append(f'Follow-up task {i}: enter a valid "Send reminder to" email, so the reminder reaches someone.')
    # 规则 2：全部待办 Closed（案例闭环）必须有最终文件——链接或上传的文件（v3 Phase-50）；Pending 案例不算结案（v3 Phase-41）。
    if (closing_tasks_closes_case(b.get("meetingDecision")) and rollup_action_status(follow_ups) == "Closed"
            and not final_doc and not has_final_files):
        out.append("All follow-up actions are now Closed, which closes the case — "
                   "enter the Final PPT / Supporting Document Link or attach the file first.")
    if final_doc and not valid_http_url(final_doc):
        out.append("The Final PPT / Supporting Document Link must be a full URL (starting with http:// or https://).")
    return out


def validate_case_edit(b: dict, *, imported: bool = False, has_files: bool = False,
                       has_final_files: bool = False) -> str | None:
    """全部问题换行连接；None 表示通过。"""
    return "\n".join(case_edit_problems(b, imported=imported, has_files=has_files,
                                         has_final_files=has_final_files)) or None


def year_week(case: dict) -> tuple[int | None, int]:
    return case_year(case), int(case.get("weekNum") or 0)


def renumber_weeks(cases: list[dict], weeks: set[tuple[int | None, int]]) -> list[dict]:
    """v3 Phase-21：把这些"年份 + 周"里的案例号按原顺序重排成 1、2、3…（删除或改走案例后补空号）。

    同号的几行（Excel 里合并的 '#'）仍然同号；返回改了号的案例，调用方负责写库。"""
    changed: list[dict] = []
    for key in weeks:
        in_week = [c for c in cases if year_week(c) == key]
        rank = {n: i for i, n in enumerate(sorted({int(c.get("caseNumber") or 0) for c in in_week}), start=1)}
        for c in in_week:
            new = rank[int(c.get("caseNumber") or 0)]
            if c.get("caseNumber") != new:
                c["caseNumber"] = new
                changed.append(c)
    return changed


def move_case_to_week(case: dict, day: date, cases: list[dict]) -> bool:
    """v3 Phase-19（Sourcing admin 要求）：把案例改到 day 所在 ISO 周（存那周的周三），案例号排到那周最后。

    返回是否真的换了周（同一周内改日期只对齐到周三，不动案例号）。"""
    year, week, _ = day.isocalendar()
    wednesday = date.fromisocalendar(year, week, 3)
    moved = (case_year(case), int(case.get("weekNum") or 0)) != (year, week)
    if moved:
        same_week = [int(c.get("caseNumber") or 0) for c in cases
                     if c.get("id") != case.get("id") and int(c.get("weekNum") or 0) == week and case_year(c) == year]
        case["caseNumber"] = (max(same_week) + 1) if same_week else 1
    case.update({
        "weekNum": week, "meetingYear": year, "meetingDateISO": wednesday.isoformat(),
        "meetingDateLabel": (f"{calendar.day_abbr[wednesday.weekday()]}, {calendar.month_abbr[wednesday.month]} "
                             f"{wednesday.day}, {wednesday.year}"),
    })
    return moved


def _settle_task(task: dict, previous: dict, today: str) -> None:
    """保存一条待办时的收尾：服务端记录沿用库里的，按截止日重判 Open / Overdue，重算分类。"""
    # 浏览器可能携带过期快照；投递记录、每日去重标记、反馈与关闭记录（v3 Phase-14）以当前数据库为准。
    for key in ("lastReminder", "lastAutoReminderDate", "feedback", "closure", "carriedFrom"):  # carriedFrom：v3 Phase-52
        task.pop(key, None)
        if key in previous:
            task[key] = deepcopy(previous[key])
    days_until = _days_until_due(today, task.get("dueDate"))
    if task.get("status") in ("Open", "Overdue"):
        # 没有截止日就谈不上逾期：清空截止日后回到 Open（与 set_task_due_date 一致）
        task["status"] = "Overdue" if days_until is not None and days_until < 0 else "Open"
    task["categories"] = categorize_task(task)  # v3 Phase-18：分类由关键词判定，标签是自由文本


# v3 Phase-29：Follow-ups 页单条编辑能改的字段（与案例编辑页的待办表单一致）
TASK_EDIT_FIELDS = ("task", "tags", "responsible", "ownerFunction", "dueDate", "status", "notes",
                    "notifyEmail", "cc", "channel")


def task_edit_problems(case: dict, task_id: str, fields: dict) -> list[str]:
    """单条编辑的门槛，与 case_edit_problems 里管待办的两条一致（文案同前端）。"""
    out: list[str] = []
    if fields.get("status") != "Closed" and not (fields.get("notifyEmail") or "").strip():
        out.append('Enter a valid "Send reminder to" email, so the reminder reaches someone.')
    tasks = [fields if t.get("id") == task_id else t for t in case.get("followUps") or []]
    if (closing_tasks_closes_case(case.get("meetingDecision")) and rollup_action_status(tasks) == "Closed"
            and not has_final_doc(case)):
        out.append("This closes the last open follow-up of the case — add the Final PPT / Supporting Document "
                   "(link or file) on the case page first (Edit Case), then close this task.")
    return out


def set_task_due_date(case: dict, task: dict, due: str) -> None:
    """v3 Phase-49：只改截止日；未关闭的按新日期重判 Open / Overdue（没有截止日即 Open），重算案例 actionStatus。"""
    task["dueDate"] = due if due and due != "—" else ""
    if task.get("status") != "Closed":
        days_until = _days_until_due(today_iso(), task["dueDate"])
        task["status"] = "Overdue" if days_until is not None and days_until < 0 else "Open"
    case["actionStatus"] = rollup_action_status(case["followUps"])


def apply_task_edit(case: dict, task_id: str, fields: dict) -> dict:
    """把单条编辑合并进案例里的这条待办，收尾后重算案例的 actionStatus；返回这条待办。"""
    task = next(t for t in case.get("followUps") or [] if t.get("id") == task_id)
    previous = deepcopy(task)
    task.update({k: deepcopy(fields[k]) for k in TASK_EDIT_FIELDS if k in fields})
    task["notify"] = task.get("responsible") or ""  # 与编辑页一致：提醒称呼跟着负责人
    _settle_task(task, previous, today_iso())
    case["actionStatus"] = rollup_action_status(case["followUps"])
    return task


def edit_spend_inputs(c: dict, b: dict) -> tuple[int, int]:
    """这次保存的 bundle Peak Year / Lifetime Spend（原币）：请求不带时原值不动（有汇率的案例用 *Entered）。"""
    fx = c.get("fx")
    peak_in, life_in = b.get("peakYearSpend"), b.get("lifetimeSpend")
    if peak_in is None:
        peak_in = (c.get("peakYearSpendEntered") if fx else c.get("peakYearSpend")) or 0
    if life_in is None:
        life_in = (c.get("lifetimeSpendEntered") if fx else c.get("lifetimeSpend")) or 0
    return int(peak_in), int(life_in)


def edit_decision_level(c: dict, b: dict, *, admin_choice: bool) -> str:
    """v3 Phase-45：编辑保存后的 Decision Level。

    admin_choice=True（Sourcing admin 的请求里带了非空级别）：按 admin 选的——页面上改金额时下拉框已自动跟着变，
    admin 再改回别的就是有意定的例外。其他情况不认请求里的级别：录入的 Lifetime Spend（原币）改了就换算成欧元
    按门槛重算；没改（或清成 0、金额未知）就保留原级别，历史例外和 admin 改过的不会因为别人记录决议被冲掉。
    比原币不比欧元：Phase-15 之前逐行换算的外币案例，欧元合计可能和"合计一次换算"差 1 欧元。"""
    if admin_choice and b.get("decisionLevel"):
        return b["decisionLevel"]
    _, life_in = edit_spend_inputs(c, b)
    entered_before = c.get("lifetimeSpendEntered") if c.get("fx") else None
    if entered_before is None:
        entered_before = c.get("lifetimeSpend") or 0
    if life_in > 0 and life_in != int(entered_before):
        return decision_level_for(to_eur(life_in, fx_of(c.get("fx"))))
    return c.get("decisionLevel") or ""


def apply_case_edit(c: dict, b: dict, commercial: dict | None = None) -> None:
    """对应模板 saveCaseBtn 的 Object.assign 段：合并字段、汇总金额、重算 actionStatus。

    commercial：请求里带了商务字段时才传（按原币填写，沿用案例的汇率折算）；不带则原值不动。"""
    # 零件行上的项目 / 类型 / 供应商：行上留空的沿用请求的案例级值，再沿用案例原值
    part_numbers = bundle_rows(b.get("partNumbers") or [], {k: b.get(k) or c.get(k, "") for k in ROW_BUNDLE_KEYS})
    fx = c.get("fx")
    if commercial is not None:
        c.update(commercial_fields(commercial, fx_of(fx)))
    # 编辑页按原币填写；沿用提交时记录的汇率，之后管理员改汇率不会悄悄改动这个案例。
    # 旧数据没有汇率：按 1 处理，金额原样，也不留 *Entered 痕迹。
    peak_in, life_in = edit_spend_inputs(c, b)
    spend = convert_spend(part_numbers, fx_of(fx), peak_in, life_in)
    part_numbers = spend["partNumbers"]
    if fx:
        c["peakYearSpendEntered"] = spend["peakYearSpendEntered"]
        c["lifetimeSpendEntered"] = spend["lifetimeSpendEntered"]
    else:
        c.pop("peakYearSpendEntered", None)
        c.pop("lifetimeSpendEntered", None)
        for p in part_numbers:
            for key in (f"{k}Entered" for k in ROW_MONEY_KEYS):
                p.pop(key, None)
    total_peak, total_life = spend["peakYearSpend"], spend["lifetimeSpend"]
    summary = bundle_summary(part_numbers)
    existing_tasks = {t.get("id"): t for t in c.get("followUps") or []}
    follow_ups = deepcopy(b.get("followUps") or [])
    today = today_iso()
    for task in follow_ups:
        _settle_task(task, existing_tasks.get(task.get("id"), {}), today)
    c.update({
        "partNumber": part_numbers[0].get("partNumber", ""),
        "partDescription": part_numbers[0].get("partDescription", ""),
        "partNumbers": part_numbers if len(part_numbers) > 1 else None,
        "region": b.get("region", c["region"]), "project": summary["project"],
        "family": b.get("family", c["family"]),
        "parentPF": b.get("parentPF", c.get("parentPF", "")),
        "partFamilyCode": b.get("partFamilyCode", c.get("partFamilyCode", "")),
        "sourcingType": summary["sourcingType"],
        "recommendedSupplier": summary["recommendedSupplier"],
        "presenter": b.get("presenter", c.get("presenter", "")),
        "decisionLevel": b.get("decisionLevel", c["decisionLevel"]),
        "peakYearSpend": total_peak, "leadTime": b.get("leadTime", c.get("leadTime", "")),
        "lifetimeSpend": total_life,
        "committeeDiscussion": b.get("committeeDiscussion", c.get("committeeDiscussion", "")),
        "meetingDecision": b.get("meetingDecision", c["meetingDecision"]),
        "sourcingPresentationLink": (b.get("sourcingPresentationLink") or "").strip(),
        "finalDocLink": (b.get("finalDocLink") or "").strip(),
        "followUps": follow_ups,
    })
    apply_commodity_edit(c, b)
    sync_row_commercial(c, part_numbers)
    # v3 Phase-41：Pending 案例也可能有待办，状态同样按待办汇总（没有待办时仍是 None）
    c["actionStatus"] = rollup_action_status(c["followUps"])


# v3 Phase-57：登记信息编辑不碰的字段 —— 会议的结果与 Edit Case 专有的，一律沿用案例原值
REGISTRATION_KEPT_KEYS = ("meetingDecision", "committeeDiscussion", "sourcingPresentationLink", "finalDocLink",
                          "followUps", "leadTime", "decisionLevel")


def registration_edit_block(case: dict, cases: list[dict], what: str = "registration details") -> str | None:
    """v3 Phase-57：这条记录现在能不能改登记信息（与谁来改无关）；能改返回 None，否则返回原因（页面直接显示）。

    用户 2026-12-14 定：只在 Pending（还没上会定下来）时可改；只改这个案例最近的一次登场，旧的会议记录不动。
    v3 Phase-58：演示文件同一套时机，what 只换提示里的说法。"""
    if case.get("meetingDecision") != "PENDING":
        return (f"The {what} can only be changed while the case is Pending — "
                "ask a Manager or the Sourcing admin.")
    if not latest_appearance(case, cases):
        return "Only the latest meeting record of this case can be changed — open the latest one in the Case Lifecycle."
    return None


def registration_edit_problems(case: dict, edit: dict, merged: dict) -> list[str]:
    """v3 Phase-57：登记信息改完还得是一份合格的登记 —— 与提交页同样的门槛（代替编辑页较宽的 commercial_state_problems）。

    bundle 金额按录入的原币判断须大于 0（小额外币折成欧元可能取整为 0）；四个价格、Tooling Payment、BPG / FRA 答案与
    CQA 理由按合并后的案例判断（文案同提交页）。不查的：编辑页本来就有的 Region（case_edit_problems）、登记单上的筛查问题。"""
    out: list[str] = []
    # 行上的项目 / 类型 / 供应商按请求原样查：留空会被 apply_case_edit 补成案例的汇总值（"A, B"），不能放过（审查发现）
    if rows_error := bundle_rows_error(edit.get("partNumbers") or []):
        out.append(rows_error)
    # Cluster 只能选清单里的，或保留案例原来的值（同 Commodity 的规则）；已选 Commodity 时 Cluster 跟着它，请求值不起作用
    cluster = edit.get("cluster") or ""
    if cluster and cluster not in commodities.CLUSTERS and cluster != (case.get("cluster") or ""):
        out.append("Choose the Cluster from the list.")
    peak_in, life_in = edit_spend_inputs(case, edit)
    if peak_in <= 0 or life_in <= 0:
        out.append("⚠ Please enter the bundle Peak Year Spend and Lifetime Spend (the total for all part numbers) — "
                   "both must be greater than 0.")
    life_eur = int(merged.get("lifetimeSpend") or 0) if merged.get("spendCurrency") == "EUR" else None
    return out + commercial_problems({**merged, "partNumbers": part_number_lines(merged)}, life_eur)


def registration_edit(case: dict, b: dict) -> dict:
    """v3 Phase-57：把登记信息请求补成一份完整的编辑（同 Edit Case 的格式），交给同一套校验与合并。

    REGISTRATION_KEPT_KEYS 取案例原值；commodity 为 None（原值不动，Cluster 仍跟着已选的 Commodity）。"""
    edit = deepcopy(b)
    for key in REGISTRATION_KEPT_KEYS:
        edit[key] = deepcopy(case.get(key)) or ([] if key == "followUps" else "")
    edit["commodity"] = None
    return edit


def commodity_problem(c: dict, commodity: str | None) -> str | None:
    """v3 Phase-37：编辑页只能选规范清单里的 Commodity、留空，或保留案例原来的值（导入时认不出的 "SO02" 之类）。"""
    if commodity is None or commodity in ("", c.get("commodity") or "") or commodities.cluster_of(commodity):
        return None
    return "Choose the Commodity from the list."


def apply_commodity_edit(c: dict, b: dict) -> None:
    """v3 Phase-37：Cluster / Commodity 一起合并。规范 Commodity 决定 Cluster；请求不带 commodity（旧页面）时原值不动。
    改动过就标 commodityEdited，以后词表重算（service.normalize_commodities）以手改为准。"""
    before = (c.get("cluster") or "", c.get("commodity") or "")
    commodity = b.get("commodity")
    if commodity is None:
        commodity = c.get("commodity") or ""
    cluster = commodities.cluster_of(commodity) or b.get("cluster", c.get("cluster", "")) or ""
    c["cluster"], c["commodity"] = cluster, commodity
    if (cluster, commodity) != before:
        c["commodityEdited"] = True

# ============================= 登记：确认 / 退回 / 删除 =============================


def appearance_key(c: dict) -> tuple[int, int, int]:
    """同一案例各次登场的先后：年份、周、案例号（与页面 historyFor 的排序一致）。"""
    return (case_year(c) or 0, int(c.get("weekNum") or 0), int(c.get("caseNumber") or 0))


def latest_appearance(case: dict, cases: list[dict]) -> bool:
    """这条记录是不是这个 SWAT 号最近的一次登场（排序同页面；完全并列时取存储顺序里后面那条，同页面）。"""
    same = sorted((c for c in cases if c.get("swatId") == case.get("swatId")), key=appearance_key)
    return bool(same) and same[-1] is case


def next_split_id(swat: str, cases: list[dict], submissions: list[dict]) -> str:
    """v3 Phase-53：拆出来的案例编号 = 原号加后缀（用户 2026-11-23 定）：B/2026/00135 → B/2026/00135-2，已占用就 -3…"""
    taken = {c.get("swatId") for c in cases} | {s.get("caseId") for s in submissions} | {s.get("approvedSwatId") for s in submissions}
    n = 2
    while f"{swat}-{n}" in taken:
        n += 1
    return f"{swat}-{n}"


def split_problems(case: dict, cases: list[dict], b: dict) -> list[str]:
    """拆分前的检查，一次列全（文案同前端）。"""
    out: list[str] = []
    rows = case.get("partNumbers") or []
    idx = b.get("partIndexes") or []
    expected = b.get("expectedPartNumbers")
    if expected is not None and expected != [r.get("partNumber", "") for r in rows]:
        # 打开面板后别人拆过 / 改过零件行：按位置勾的已经对不上了
        return ["This case has changed since you opened Split case — reload the page and try again."]
    if len(rows) < 2:
        out.append("Only a case with two or more part numbers can be split.")
    elif not idx or len(set(idx)) != len(idx) or any(i < 0 or i >= len(rows) for i in idx):
        out.append("Tick the part numbers to move to the new case.")
    elif len(idx) == len(rows):
        out.append("Leave at least one part number on this case — tick only the ones to move.")
    if not latest_appearance(case, cases):
        out.append("Only the latest meeting record of a case can be split.")
    if not (b.get("region") or "").strip():
        out.append("Select at least one Region for the new case.")
    if not (b.get("peakYearSpend") or 0) > 0 or not (b.get("lifetimeSpend") or 0) > 0:
        out.append("Enter the Peak Year Spend and Lifetime Spend of the part numbers you move.")
    if not (b.get("remainingPeakYearSpend") or 0) > 0 or not (b.get("remainingLifetimeSpend") or 0) > 0:
        out.append("Enter the Peak Year Spend and Lifetime Spend that stay with this case.")
    return out


def _set_rows_and_spend(record: dict, rows: list[dict], peak: int, life: int) -> None:
    """拆分后一边的零件行与 bundle 金额：金额按案例原币（有汇率的用 *Entered），沿用案例自己的汇率折算欧元。"""
    fx = record.get("fx")
    summary = bundle_summary(rows)
    record.update({
        "partNumber": rows[0].get("partNumber", ""), "partDescription": rows[0].get("partDescription", ""),
        "partNumbers": rows if len(rows) > 1 else None,
        "project": summary["project"], "sourcingType": summary["sourcingType"],
        "recommendedSupplier": summary["recommendedSupplier"],
        "peakYearSpend": to_eur(peak, fx_of(fx)), "lifetimeSpend": to_eur(life, fx_of(fx)),
    })
    if fx:
        record["peakYearSpendEntered"], record["lifetimeSpendEntered"] = peak, life
    if len(rows) == 1 and rows[0].get("sourcingId"):
        record["sourcingId"] = rows[0]["sourcingId"]  # bundle 拆到只剩一行：行上的 SWAT 号放到顶层，演示文件匹配照样认得
    sync_row_commercial(record, rows)


def split_case(case: dict, cases: list[dict], submissions: list[dict], b: dict) -> dict:
    """v3 Phase-53：把勾选的零件号拆成同一周的一个新案例（领导 2026-11-23：8 个零件里 EU 的先批，NA 的 2 个留 Pending）。

    新案例复制登记信息，决议 Pending，地区按这次选的；待办、演示文件、结案文件都留在原案例（文件不复制，免得删一边丢另一边）。
    两边各自的金额由经理填写；Decision Level 按各自的 Lifetime Spend 重算（原案例金额没变时保留原级别）。
    两边互相记下拆分关系。调用方先跑 split_problems。返回新案例（原案例就地修改）。"""
    rows = case["partNumbers"]
    idx = set(b["partIndexes"])
    moved = [deepcopy(r) for i, r in enumerate(rows) if i in idx]
    keep = [r for i, r in enumerate(rows) if i not in idx]
    now = na_now()
    week = week_label(case)
    year = case_year(case)
    same_week = [int(c.get("caseNumber") or 0) for c in cases
                 if int(c.get("weekNum") or 0) == int(case.get("weekNum") or 0) and case_year(c) == year]
    new = deepcopy(case)
    for key in ("followUps", "files", "finalDocFiles", "followUpsMoved", "splitInto", "source", "lastReminder",
                "decisionText", "sourcingId"):  # decisionText：Excel 原决议文字，不属于新的 Pending 案例
        new.pop(key, None)
    new.update({
        "id": next_case_row_id(cases), "swatId": next_split_id(case["swatId"], cases, submissions),
        "caseNumber": (max(same_week) + 1) if same_week else 1,
        "region": b["region"], "meetingDecision": "PENDING", "caseStatus": "Open", "actionStatus": None,
        "followUps": [], "files": [], "finalDocLink": "", "createdDate": fmt_submitted_at(now),
        "committeeDiscussion": f"Split from {case['swatId']} ({week}): {len(moved)} part number"
                               f"{'' if len(moved) == 1 else 's'} moved to this case for a further update and decision.",
        "closure": {"status": "Open", "closureDate": "—", "closureComment": "Awaiting committee review.", "closureEvidence": "—"},
        "splitFrom": {"swatId": case["swatId"], "caseId": case["id"], "week": week, "when": fmt_when(now)},
    })
    _set_rows_and_spend(new, moved, int(b["peakYearSpend"]), int(b["lifetimeSpend"]))
    new["decisionLevel"] = decision_level_for(new["lifetimeSpend"])
    level = edit_decision_level(case, {"lifetimeSpend": int(b["remainingLifetimeSpend"])}, admin_choice=False)
    _set_rows_and_spend(case, keep, int(b["remainingPeakYearSpend"]), int(b["remainingLifetimeSpend"]))
    case["decisionLevel"] = level
    return new


def link_split(case: dict, new: dict) -> None:
    """原案例记下拆到了哪（新案例落库、拿到最终行号之后再调）。"""
    count = len(new.get("partNumbers") or [None])
    case.setdefault("splitInto", []).append(
        {"swatId": new["swatId"], "caseId": new["id"], "count": count, "when": new["splitFrom"]["when"]})


def carry_open_follow_ups(case: dict, cases: list[dict]) -> list[dict]:
    """v3 Phase-52：同一 SWAT 号再次登记（comeback / Bring back to review）确认后，之前各次登场里还没关的待办
    转到这一次继续跟踪（领导 2026-11-23："keep the follow up actions, not lost"）。已关闭的留在原来那次。
    待办原样搬过去（编号、反馈、提醒记录都不变），记下来自哪一周；原来那次记下转走了几条、转到哪一周。
    返回被改动的旧登场记录（调用方负责落库）。"""
    changed: list[dict] = []
    to_week = week_label(case)
    for prev in cases:
        # 只从更早的登场转（同号又登记了更早一周的，不把后面那次的待办拉回来）
        if prev is case or prev.get("swatId") != case.get("swatId") or appearance_key(prev) >= appearance_key(case):
            continue
        keep = [t for t in prev.get("followUps") or [] if t.get("status") == "Closed"]
        move = [t for t in prev.get("followUps") or [] if t.get("status") != "Closed"]
        if not move:
            continue
        from_week = week_label(prev)
        for t in move:
            t["carriedFrom"] = {"caseId": prev["id"], "week": from_week}
        case.setdefault("followUps", []).extend(move)
        prev["followUps"] = keep
        prev.setdefault("followUpsMoved", []).append(
            {"toCaseId": case["id"], "week": to_week, "count": len(move), "when": fmt_when(na_now()),
             "keptTaskIds": [t.get("id") for t in keep]})
        prev["actionStatus"] = rollup_action_status(keep)
        changed.append(prev)
    if case.get("followUps"):
        case["actionStatus"] = rollup_action_status(case["followUps"])
    return changed


def confirm_submission(sub: dict, cases: list[dict]) -> dict:
    """确认登记：提交置 Confirmed，建一条 PENDING 案例登场记录。"""
    sub["status"] = "Registration Confirmed"
    sub["approvedSwatId"] = sub.get("caseId") or sub.get("existingSwatId") or next_swat_id(cases, [sub])
    w = sub.get("meetingWeekNum") or (max(c["weekNum"] for c in cases) if cases else 1)
    part_numbers = sub.get("partNumbers")
    meeting_date = sub.get("meetingDateISO") or ""
    meeting_year = (date.fromisoformat(meeting_date).isocalendar().year
                    if _days_until_due(today_iso(), meeting_date) is not None else None)
    # v3 Phase-21：按"年份 + 周"编号（之前只看周号，2026-KW42 接着 2025-KW42 的历史从 4 号排起）
    same_week = [int(c.get("caseNumber") or 0) for c in cases if int(c.get("weekNum") or 0) == w
                 and (meeting_year is None or case_year(c) == meeting_year)]
    case_number = (max(same_week) + 1) if same_week else 1
    case = mk_case({
        "weekNum": w, "caseNumber": case_number,
        "swatId": sub["approvedSwatId"],
        "partNumber": sub.get("partNumber", ""), "partDescription": sub.get("partDescription", ""),
        "partNumbers": part_numbers if part_numbers and len(part_numbers) > 1 else None,
        "region": sub.get("region", ""), "project": sub.get("project", ""),
        "family": sub.get("family", ""), "cluster": sub.get("cluster", ""),
        "parentPF": sub.get("parentPF", ""), "partFamilyCode": sub.get("partFamilyCode", ""),
        "sourcingType": sub.get("sourcingType", ""), "recommendedSupplier": sub.get("recommendedSupplier", ""),
        "presenter": sub.get("presenter", ""), "decisionLevel": sub.get("decisionLevel", ""),
        "peakYearSpend": sub.get("peakYearSpend") or 0, "leadTime": sub.get("leadTime") or "",
        "lifetimeSpend": sub.get("lifetimeSpend") or 0,
        "committeeDiscussion": "",  # v3 Phase-55：留空，会后直接写纪要，不用先删占位句
        "submitterComments": sub.get("committeeDiscussion") or "",
        "meetingDecision": "PENDING", "caseStatus": "Open", "actionStatus": None,
        "meetingDateLabel": sub.get("meetingDateLabel") or None,
        "meetingDateISO": meeting_date, "meetingYear": meeting_year,
        "files": deepcopy(sub.get("files") or []),  # v3 Phase-5：提交时上传的演示文件随登记带进案例
        "createdDate": sub.get("submittedAt") or None,
        "followUps": [],
        "closure": {"status": "Open", "closureDate": "—", "closureComment": "Awaiting committee review.", "closureEvidence": "—"},
    }, cases)
    for key in (*SPEND_META_KEYS, *COMMERCIAL_KEYS, "lateRegistration"):  # 旧提交单没有这些字段，案例也就不带
        if key in sub:
            case[key] = deepcopy(sub[key])
    return case


def case_submission(case: dict, submissions: list[dict], cases: list[dict] | None = None) -> dict | None:
    """这个案例的登记单（已确认、同一 SWAT 号、案例创建时间 = 登记提交时间）；Excel 导入的案例没有，返回 None。

    v3 Phase-53：拆出来的案例沿用原案例的登记单。"""
    origin = next((c for c in cases or [] if c.get("id") == (case.get("splitFrom") or {}).get("caseId")), None)
    if origin is not None:
        return case_submission(origin, submissions, cases)
    return next((s for s in submissions
                 if s.get("status") == "Registration Confirmed" and s.get("approvedSwatId") == case.get("swatId")
                 and s.get("submittedAt") == case.get("createdDate")), None)


def is_case_submitter(case: dict, submissions: list[dict], email: str, cases: list[dict] | None = None) -> bool:
    """v3 Phase-31：这个案例是不是这个人登记的。

    现查登记单（case_submission），不在案例上另存提交人（公司不允许多一份个人信息）。Excel 导入的案例没有登记单，永远不是。"""
    email = (email or "").strip().lower()
    sub = case_submission(case, submissions, cases)
    return bool(email) and sub is not None and (sub.get("submitterEmail") or "").strip().lower() == email


# v3 Phase-59（领导 2026-12-15）：待办进展邮件不再发给全部经理 —— 账号上勾负责范围，按案例匹配。
# "Family" = 登记单上 Family Case 答 Yes；"All" = 所有案例（比如想全看的负责人）
FEEDBACK_SCOPES = (*REGION_CODES, "Family", "All")


def case_feedback_tags(case: dict, submissions: list[dict], cases: list[dict] | None = None) -> set[str]:
    """案例对上哪些负责范围：Region 里的每个地区（"EU + NA" 两个都算），登记单 Family Case = Yes 再加 "Family"。"""
    tags = {part.strip().upper() for part in str(case.get("region") or "").split("+")} & set(REGION_CODES)
    sub = case_submission(case, submissions, cases)
    if sub is not None and sub.get("isFamilyCase") == "Yes":
        tags.add("Family")
    return tags


def feedback_recipients(case: dict, users: list[dict], submissions: list[dict],
                        cases: list[dict] | None = None) -> list[str]:
    """v3 Phase-59：进展邮件发给谁 —— 负责范围对上这个案例的在用 Manager / Sourcing admin 账号；
    一个都没对上时发给在用的 Sourcing admin，保证有人知道要批。谁能批准不变（经理及以上都能批）。"""
    tags = case_feedback_tags(case, submissions, cases)
    active = [u for u in users if u.get("role") in ("npi_manager", "admin") and not u.get("disabled")]
    matched = [u for u in active if "All" in (scope := set(u.get("feedbackScope") or [])) or scope & tags]
    chosen = matched or [u for u in active if u.get("role") == "admin"]
    return sorted({u["email"] for u in chosen})


def iter_attachments(cases: list[dict], submissions: list[dict]):
    """全部附件记录：案例与登记单的 files、案例的结案文件（v3 Phase-50），加待办反馈的证据（v3 Phase-14）。登记单确认后同一条记录也在案例上。"""
    for record in (*cases, *submissions):
        yield from record.get("files") or []
    for case in cases:
        yield from case.get("finalDocFiles") or []  # v3 Phase-50：结案文件
        for task in case.get("followUps") or []:
            for fb in task.get("feedback") or []:
                yield from fb.get("files") or []


def case_attachments(cases: list[dict], submissions: list[dict], swat_id: str) -> list[dict]:
    """v3 Phase-27：删除该 SWAT 时要一并清掉的附件（全部登场行 + 指向它的登记单），按 id 去重。"""
    rows = [c for c in cases if c.get("swatId") == swat_id]
    subs = [s for s in submissions if s.get("approvedSwatId") == swat_id]
    return list({f["id"]: f for f in iter_attachments(rows, subs) if f.get("id")}.values())


def delete_case_by_swat(cases: list[dict], submissions: list[dict], swat_id: str) -> bool:
    """管理员删除：移除该 SWAT 全部登场行；指向它的提交级联置 Deleted，不留孤儿。

    v3 Phase-27：附件随案例删除，级联的登记单上同一批文件记录也清空，不再指向已删的文件。"""
    if not any(c.get("swatId") == swat_id for c in cases):
        return False
    cases[:] = [c for c in cases if c.get("swatId") != swat_id]
    for s in submissions:
        if s.get("approvedSwatId") == swat_id:
            s["status"] = "Deleted"
            s["rejectReason"] = f"Case {swat_id} was deleted by an admin."
            s["files"] = []
    return True

# ============================= 提醒引擎（每日检查 + 手动发送） =============================

# v3 Phase-54（用户 2026-12-01 定）：自动提醒只在工作时间发——周一到周五、参考时区（SC_TIMEZONE，
# 服务器为 Europe/Berlin）09:00 以后。逾期标记不受影响，过了半夜照常更新。
REMINDER_SEND_HOUR = 9


def in_send_window(now: datetime) -> bool:
    """现在能不能发自动提醒：工作日（周一=0 … 周五=4）且已过 REMINDER_SEND_HOUR 点。"""
    return now.weekday() < 5 and now.hour >= REMINDER_SEND_HOUR


def reminder_check_due(settings: dict, now: datetime) -> bool:
    """后台整点循环要不要跑每日检查：今天还没跑过（先把逾期标出来），或已进发送时段而今天还没发过。"""
    today = now.date().isoformat()
    if settings.get("lastRunDate") != today:
        return True
    return in_send_window(now) and settings.get("lastSendDate") != today


def _reminder_fires(days_until: int, days_before: int, on_due_date: bool, overdue_every: int) -> bool:
    """某一天（距截止 days_until 天）按规则该不该提醒——不管那天是不是工作日。"""
    if days_before > 0 and days_until == days_before:
        return True
    if days_until == 0 and on_due_date:
        return True
    return days_until < 0 and overdue_every > 0 and (-days_until) % overdue_every == 0


def _reminder_label(days_until: int) -> str:
    """提醒标题按今天的实际情况写（周一补发周末那封时写"已超期 N 天"，不写当时的"今天到期"）。"""
    if days_until > 0:
        return f"Due in {days_until} day{'s' if days_until != 1 else ''}"
    if days_until == 0:
        return "Due today"
    return f"Overdue by {-days_until} day{'s' if days_until != -1 else ''}"


def run_daily_reminder_check(cases: list[dict], settings: dict, log: list[dict], *,
                             force: bool = False, base_url: str = "") -> dict:
    """对应模板 runDailyReminderCheck：逾期标记、按规则发送（v1 模拟——写日志不外发）。

    log 为最新在前；每任务每日最多一次（lastAutoReminderDate 守卫）；v3 Phase-41 起 PENDING 案例的待办也参与。
    返回值 changed 为本次被修改的案例 id 列表 —— 持久层据此做按行增量写，不再全表重写。

    v3 Phase-54：逾期标记随时更新；发送只在 in_send_window 内（force 也一样）。周一把周六、周日
    本该发的一并补上（按规则那几天任一天该提醒，今天就发一封，标题按今天的实际情况写）。
    """
    now = na_now()
    today = now.date().isoformat()
    overdue_marked = sent = 0
    changed: set[str] = set()
    days_before = int(settings.get("daysBefore") or 0)
    on_due_date = bool(settings.get("onDueDate"))
    overdue_every = int(settings.get("overdueEveryDays") or 0)
    can_send = bool(settings.get("enabled")) and in_send_window(now)
    catch_up_days = 2 if now.weekday() == 0 else 0  # 周一：周六（+2）、周日（+1）没发的补上
    for c in cases:
        for t in c.get("followUps") or []:
            if t.get("status") not in ("Open", "Overdue"):
                continue
            days_until = _days_until_due(today, t.get("dueDate"))
            if days_until is None:
                # 没有截止日就谈不上逾期：旧数据里停在 Overdue 的改回 Open（用户 2026-11-20 定）；也不发提醒
                if t.get("status") == "Overdue":
                    t["status"] = "Open"
                    changed.add(c["id"])
                continue
            if days_until < 0 and t.get("status") == "Open":
                t["status"] = "Overdue"
                overdue_marked += 1
                changed.add(c["id"])
            elif days_until >= 0 and t.get("status") == "Overdue":
                t["status"] = "Open"
                changed.add(c["id"])
            if not can_send:
                continue
            if t.get("lastAutoReminderDate") == today:
                continue
            if not any(_reminder_fires(days_until + k, days_before, on_due_date, overdue_every)
                       for k in range(catch_up_days + 1)):
                continue
            trigger = _reminder_label(days_until)
            rc = task_recipient(t)
            cc = ", ".join(x for x in [rc["cc"], settings.get("alwaysCc")] if x)
            channel = t.get("channel") or settings.get("channel")
            entry = {
                # id：外发完成后按它回填 delivery（外发不占用数据库事务，见 main._run_check_if_due）
                "id": uuid.uuid4().hex,
                "when": fmt_when(now), "trigger": trigger, "swatId": c["swatId"], "taskId": t.get("id", ""), "task": t["task"],
                "to": rc["email"] or "(no email on file)", "cc": cc, "channel": channel,
                "message": reminder_message(c, t, base_url),
            }
            log.insert(0, entry)
            t["lastAutoReminderDate"] = today
            t["lastReminder"] = {"when": entry["when"], "channel": channel, "to": entry["to"],
                                 "message": entry["message"], "auto": True}
            sent += 1
            changed.add(c["id"])
        rolled = rollup_action_status(c.get("followUps") or [])
        if rolled != c.get("actionStatus"):
            c["actionStatus"] = rolled
            changed.add(c["id"])
    overdue_total = open_total = 0
    for c in cases:
        for t in c.get("followUps") or []:
            if t.get("status") == "Overdue":
                overdue_total += 1
            elif t.get("status") == "Open":
                open_total += 1
    settings["lastRunDate"] = today
    if in_send_window(now):
        settings["lastSendDate"] = today  # 今天的发送轮已跑（提醒关着也算：之后打开要等明天，同 lastRunDate 原行为）
    settings["lastRun"] = {"when": fmt_when(now), "auto": not force, "overdueMarked": overdue_marked,
                           "sent": sent, "overdueTotal": overdue_total, "openTotal": open_total}
    return {"overdueMarked": overdue_marked, "sent": sent, "overdueTotal": overdue_total, "openTotal": open_total,
            "changed": sorted(changed)}


def send_manual_reminder(cases: list[dict], *, task_id: str, name: str, email: str,
                         cc: str, channel: str, base_url: str = "") -> bool:
    """手动提醒：更新收件人与 lastReminder。与模板一致——手动发送不写自动日志（行内 Sent ✓ 展示）。"""
    for c in cases:
        for t in c.get("followUps") or []:
            if t.get("id") == task_id:
                t["notify"] = name or t.get("responsible") or ""
                t["notifyEmail"] = email
                t["cc"] = cc
                t["channel"] = channel or "Email + Teams"
                t["lastReminder"] = {"when": fmt_when(na_now()), "channel": t["channel"], "to": email,
                                     "message": reminder_message(c, t, base_url)}
                return True
    return False
