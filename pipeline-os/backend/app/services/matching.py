"""Phase 1 matching engine: the transparent weighted formula from HANDOVER.md
Section 9.2, computed with lightweight heuristics instead of the Phase 2/3
stack (sentence-transformers embeddings, spaCy NER, LLM archetype classification).

STUB NOTE: `semantic_similarity`, `experience_fit`, and `company_signal` are
neutral placeholders here because they need, respectively, real embeddings,
resume-vs-JD year extraction, and a company research module — none of which
exist yet in Phase 1. Swapping them for real signals is a Phase 2/3 task and
does not change the formula shape, only how each sub-score is computed.
"""
from __future__ import annotations

VERIFIED_SKILLS = [
    "meta ads", "google ads", "search", "display", "pmax", "performance max",
    "ga4", "google analytics", "gtm", "tag manager", "looker studio", "tableau",
    "asana", "jira", "hootsuite", "sprout social", "wordpress",
    "click-to-whatsapp", "email marketing", "marketing", "brand", "campaign",
    "social media", "content", "seo",
]

DISQUALIFYING_STACK = ["hubspot", "salesforce", "braze", "marketo"]
CORE_COMPETENCY_MARKERS = ["core competency", "primary tool", "must have expert"]

TARGET_INDUSTRIES = ["edtech", "education", "fmcg", "d2c", "hospitality", "agency", "retail", "e-commerce", "ecommerce"]
ADJACENT_INDUSTRIES = ["saas", "healthtech", "fintech", "travel", "media"]

WEIGHTS = {
    "skills_match": 28,
    "experience_fit": 18,
    "semantic_similarity": 14,
    "industry_fit": 12,
    "salary_fit": 10,
    "location_fit": 8,
    "company_signal": 6,
    "education_fit": 4,
}


def _skills_match(jd_text: str) -> float:
    text = jd_text.lower()
    hits = sum(1 for kw in VERIFIED_SKILLS if kw in text)
    return min(1.0, hits / 8)  # 8+ verified-skill mentions saturates the score


def _industry_fit(jd_text: str, company_name: str) -> float:
    text = f"{jd_text} {company_name}".lower()
    if any(kw in text for kw in TARGET_INDUSTRIES):
        return 1.0
    if any(kw in text for kw in ADJACENT_INDUSTRIES):
        return 0.6
    return 0.2


def _location_fit(location: str | None, remote_flag: bool) -> float:
    if remote_flag:
        return 1.0
    loc = (location or "").lower()
    if "pune" in loc:
        return 1.0
    if not loc:
        return 0.5
    if "remote" in loc:
        return 1.0
    if "bangalore" in loc or "bengaluru" in loc or "mumbai" in loc:
        return 0.8
    return 0.3


def _salary_fit(salary_min: float | None, salary_max: float | None) -> float:
    if salary_min is None and salary_max is None:
        return 0.5
    floor = 12.0
    top = salary_max or salary_min or 0
    return 1.0 if top >= floor else 0.1


def _seniority_penalty(title: str) -> tuple[float, str | None]:
    t = title.lower()
    if any(kw in t for kw in ["director", "vp ", "vice president", "head of"]):
        return 8.0, "reach: title reads senior to target band"
    if "senior manager" in t:
        return 3.0, "reach tag: senior manager band"
    return 0.0, None


def _hard_gate_fail(jd_text: str, title: str) -> str | None:
    text = jd_text.lower()
    if any(kw in text for kw in DISQUALIFYING_STACK) and any(
        marker in text for marker in CORE_COMPETENCY_MARKERS
    ):
        return "disqualified: core-competency MarTech stack outside verified skills"
    if "director" in title.lower() and "senior manager" not in title.lower():
        return "disqualified: Director-band seniority"
    if any(kw in text for kw in ["must have direct reports", "manage a team of", "people management is mandatory"]):
        return "disqualified: mandatory people management (unresolved per HANDOVER 0.5)"
    return None


def score_job(job, warm_path: bool = False) -> tuple[float, dict, str]:
    jd_text = job.jd_text or ""
    title = job.title or ""

    gate_reason = _hard_gate_fail(jd_text, title)
    if gate_reason:
        return 0.0, {"gate_failed": gate_reason}, gate_reason

    sub_scores = {
        "skills_match": _skills_match(jd_text),
        "experience_fit": 0.7,  # stub — needs resume-vs-JD year extraction
        "semantic_similarity": 0.6,  # stub — needs sentence-transformers (Phase 2)
        "industry_fit": _industry_fit(jd_text, job.company_name or ""),
        "salary_fit": _salary_fit(job.salary_min, job.salary_max),
        "location_fit": _location_fit(job.location, job.remote_flag),
        "company_signal": 0.5,  # stub — needs company research module (4.15)
        "education_fit": 0.0 if "mba required" in jd_text.lower() else 1.0,
    }

    base_score = sum(WEIGHTS[k] * v for k, v in sub_scores.items())
    penalty, penalty_note = _seniority_penalty(title)
    adjusted = base_score * (1 + 0.30 * (1 if warm_path else 0)) - penalty
    adjusted = max(0.0, min(100.0, adjusted))

    breakdown = {"sub_scores": sub_scores, "base_score": round(base_score, 1), "warm_path": warm_path, "seniority_penalty": penalty}

    note_parts = [f"Fit {adjusted:.0f}/100."]
    if warm_path:
        note_parts.append("Warm path — referral company.")
    if penalty_note:
        note_parts.append(penalty_note)
    if sub_scores["skills_match"] < 0.3:
        note_parts.append("Low verified-skill overlap in JD text.")
    note = " ".join(note_parts)

    return round(adjusted, 1), breakdown, note
